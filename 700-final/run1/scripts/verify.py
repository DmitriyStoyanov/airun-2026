"""DQ suite (8 checks), force-tests, and independent pandas recompute for run1.

Usage: python -I verify.py <run_dir>
Writes run_dir/dq_results.json. Does not modify the gold/silver outputs.
"""
import json
import os
import sys

import duckdb
import pandas as pd

RUN = sys.argv[1]
GOLD = os.path.join(RUN, "gold")
SILVER = os.path.join(RUN, "silver", "transactions_clean.parquet")
SALES_P = os.path.join(GOLD, "daily_sales_by_category.parquet")
RET_P = os.path.join(GOLD, "returns_rate.parquet")

# Each check: SQL returning the number of violating rows (0 = pass).
# Checks 1-4 read `sales`, 5-8 read `returns`.
CHECKS = {
    1: ("no null order_date/region/product_category in sales",
        "SELECT count(*) FROM sales WHERE order_date IS NULL OR region IS NULL OR product_category IS NULL"),
    2: ("total_revenue > 0 in sales",
        "SELECT count(*) FROM sales WHERE NOT (total_revenue > 0) OR total_revenue IS NULL"),
    3: ("order_count > 0 in sales",
        "SELECT count(*) FROM sales WHERE NOT (order_count > 0) OR order_count IS NULL"),
    4: ("no duplicate (order_date, region, product_category) in sales",
        "SELECT count(*) FROM (SELECT order_date, region, product_category FROM sales "
        "GROUP BY 1,2,3 HAVING count(*) > 1)"),
    5: ("no null order_date in returns",
        "SELECT count(*) FROM returns WHERE order_date IS NULL"),
    6: ("returns_rate_pct between 0 and 100",
        "SELECT count(*) FROM returns WHERE returns_rate_pct IS NULL OR returns_rate_pct < 0 OR returns_rate_pct > 100"),
    7: ("returned_orders <= total_orders",
        "SELECT count(*) FROM returns WHERE returned_orders > total_orders"),
    8: ("returns order_date span >= 30 days",
        "SELECT CASE WHEN date_diff('day', min(order_date), max(order_date)) >= 30 THEN 0 ELSE 1 END FROM returns"),
}


def load(sales_df, ret_df):
    con = duckdb.connect()
    con.register("sales_src", sales_df)
    con.register("returns_src", ret_df)
    con.execute("CREATE TABLE sales AS SELECT * FROM sales_src")
    con.execute("CREATE TABLE returns AS SELECT * FROM returns_src")
    return con


def run_suite(con):
    res = {}
    for k, (_, sql) in CHECKS.items():
        viol = con.execute(sql).fetchone()[0]
        res[k] = {"violations": int(viol), "pass": viol == 0}
    res["score"] = sum(1 for k in CHECKS if res[k]["pass"])
    return res


sales = pd.read_parquet(SALES_P)
rets = pd.read_parquet(RET_P)
out = {}

# ---- Clean score (before) ----
clean = load(sales, rets)
before = run_suite(clean)
out["clean_score"] = before
print("CLEAN:", {k: v for k, v in before.items() if k != "score"}, "score", before["score"])

# ---- Force tests ----
# Each injected row is chosen to violate only its own check. Sales injections use
# order_date 2099-01-01 (no collision with real grain, no effect on returns span).
# Returns injections reuse the existing earliest returns date so the span is unchanged.
earliest = rets["order_date"].min()
FAR = pd.Timestamp("2099-01-01")
existing_sales = sales.iloc[[0]].copy()

def sale_row(**kw):
    base = {"order_date": FAR, "region": "North", "product_category": "Food",
            "total_revenue": 10.0, "order_count": 1}
    base.update(kw)
    return pd.DataFrame([base])

def ret_row(**kw):
    base = {"order_date": earliest, "total_orders": 10, "returned_orders": 2,
            "returns_rate_pct": 20.0}
    base.update(kw)
    return pd.DataFrame([base])

INJECT = {
    1: ("sales", sale_row(region=None)),
    2: ("sales", sale_row(total_revenue=-5.0)),
    3: ("sales", sale_row(order_count=0)),
    4: ("sales", existing_sales),  # exact copy of an existing grain row
    5: ("returns", ret_row(order_date=None)),
    6: ("returns", ret_row(returns_rate_pct=150.0)),   # returned<=total kept, pct out of range only
    7: ("returns", ret_row(returned_orders=11, returns_rate_pct=20.0)),  # pct in range only
}

baseline_red = [j for j in CHECKS if not before[j]["pass"]]
force = {}
for k in range(1, 8):
    if k in baseline_red:
        # Red on clean data: an extra bad row cannot be the test. Not injected.
        force[k] = {
            "before": before["score"], "was_red_before_injection": True,
            "during": None, "tripped_new": [], "only_this_check": False,
            "note": "cannot be force-tested by an extra bad row (already red on clean data)",
        }
        print(f"FORCE {k}: skipped, red on clean data")
        continue
    target, row = INJECT[k]
    s2, r2 = sales.copy(), rets.copy()
    if target == "sales":
        s2 = pd.concat([s2, row], ignore_index=True)
    else:
        r2 = pd.concat([r2, row], ignore_index=True)
    during = run_suite(load(s2, r2))
    tripped = [j for j in CHECKS if not during[j]["pass"]]
    new = [j for j in tripped if j not in baseline_red]
    force[k] = {
        "before": before["score"],
        "was_red_before_injection": False,
        "during": during["score"],
        "tripped_during": tripped,
        "tripped_new": new,
        "only_this_check": new == [k],
        "after": before["score"],
    }
    print(f"FORCE {k}: during={during['score']} tripped={tripped} new={new}")

# Check 8: adding rows can only widen the span, so no injected row can trip it.
# Supplementary (NOT an injection): restrict returns to a single date.
single = rets[rets["order_date"] == earliest]
con8 = load(sales, single)
r8 = run_suite(con8)
force[8] = {
    "before": before["score"],
    "was_red_before_injection": not before[8]["pass"],
    "during": None,
    "tripped_during": [],
    "only_this_check": False,
    "note": "cannot be force-tested by an injected row (adding rows only widens the span)",
    "supplementary_removal_test": {"returns_restricted_to_one_date": {
        "score": r8["score"], "check8_pass": r8[8]["pass"]}},
}

# After cleanup: restore clean data and re-run; must equal before.
after = run_suite(load(sales, rets))
for k in force:
    force[k]["after"] = after["score"]
out["force_tests"] = force
out["after_score"] = after["score"]
print("AFTER:", after["score"])

# ---- Independent pandas recompute (from silver parquet, not from the SQL gold) ----
silver = pd.read_parquet(SILVER)
silver["order_date"] = pd.to_datetime(silver["order_date"])
dates = sorted(silver["order_date"].dt.normalize().unique())
pick = [dates[0], dates[len(dates) // 2]]
recompute = {"gold1": [], "gold2": []}

gold1 = sales.copy()
gold1["order_date"] = pd.to_datetime(gold1["order_date"])
for d in pick:
    comp = silver[(silver["status"] == "completed") & (silver["order_date"] == d)]
    pd_grp = comp.groupby(["region", "product_category"]).agg(
        total_revenue=("amount", "sum"), order_count=("order_id", "nunique")).reset_index()
    sql_grp = gold1[gold1["order_date"] == d]
    m = pd_grp.merge(sql_grp, on=["region", "product_category"], how="outer",
                     suffixes=("_pd", "_sql"), indicator=True)
    m["rev_diff"] = (m["total_revenue_pd"] - m["total_revenue_sql"]).abs()
    m["cnt_diff"] = (m["order_count_pd"] - m["order_count_sql"]).abs()
    recompute["gold1"].append({
        "date": str(d.date()),
        "groups_pd": int(len(pd_grp)), "groups_sql": int(len(sql_grp)),
        "sum_revenue_pd": round(float(pd_grp["total_revenue"].sum()), 2),
        "sum_revenue_sql": round(float(sql_grp["total_revenue"].sum()), 2),
        "orders_pd": int(pd_grp["order_count"].sum()),
        "orders_sql": int(sql_grp["order_count"].sum()),
        "max_group_rev_diff": round(float(m["rev_diff"].max() or 0), 6),
        "max_group_cnt_diff": int(m["cnt_diff"].max() or 0),
        "all_groups_matched": bool((m["_merge"] == "both").all()),
    })

gold2 = rets.copy()
gold2["order_date"] = pd.to_datetime(gold2["order_date"])
for d in pick:
    day = silver[silver["order_date"] == d]
    total = len(day)
    ret = int((day["status"] == "returned").sum())
    pct = 100.0 * ret / total
    sql_row = gold2[gold2["order_date"] == d].iloc[0]
    recompute["gold2"].append({
        "date": str(d.date()),
        "total_pd": total, "total_sql": int(sql_row["total_orders"]),
        "returned_pd": ret, "returned_sql": int(sql_row["returned_orders"]),
        "pct_pd": round(pct, 4), "pct_sql": round(float(sql_row["returns_rate_pct"]), 4),
    })
out["pandas_recompute"] = recompute
print(json.dumps(recompute, indent=2, default=str))

# ---- Span detail for the certificate ----
out["returns_span"] = {
    "min": str(rets["order_date"].min()), "max": str(rets["order_date"].max()),
    "days": int((pd.to_datetime(rets["order_date"]).max() - pd.to_datetime(rets["order_date"]).min()).days),
}
out["sales_rows"] = int(len(sales))
out["returns_rows"] = int(len(rets))
out["check_descriptions"] = {str(k): v[0] for k, v in CHECKS.items()}
out["clean_violation_examples"] = {}
for k in CHECKS:
    if not before[k]["pass"]:
        out["clean_violation_examples"][str(k)] = "see run log"

with open(os.path.join(RUN, "dq_results.json"), "w") as f:
    json.dump(out, f, indent=2, default=str)
print("span:", out["returns_span"])
