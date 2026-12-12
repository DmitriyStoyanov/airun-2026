# K 7.W.2 — generate 500-row messy retail transactions into bronze/transactions_raw.csv
# Synthetic data only. Seed 42. Quality issues are exact counts, not probabilities, so the profile is verifiable.
import os, random, datetime
import numpy as np
import pandas as pd

random.seed(42)
rng = np.random.default_rng(42)
N = 500
N_DUP, N_NULL, N_NEG = 15, 25, 10          # 3% / 5% / 2%

BRONZE = "bronze" if os.path.isdir("bronze") or not os.path.isdir("kata-workspace") else "kata-workspace/bronze"
os.makedirs(BRONZE, exist_ok=True)

# base rows with unique order ids
ids = random.sample(range(10000, 99999), N)
order_id = [f"ORD-{i}" for i in ids]
customer_id = rng.integers(1000, 10000, N)
region = rng.permutation(np.repeat(["North", "South", "East", "West"], N // 4))
product_category = rng.choice(["Electronics", "Clothing", "Food", "Home", "Sports"], N)
quantity = rng.integers(1, 11, N)
status = rng.permutation(np.repeat(["completed", "returned", "pending"], [400, 75, 25]))

# dates 2024-01-01..2024-12-31, three formats in roughly even mix
start = datetime.date(2024, 1, 1)
dates = [start + datetime.timedelta(days=int(d)) for d in rng.integers(0, 366, N)]
fmts = rng.integers(0, 3, N)
def fmt(d, k):
    return [d.strftime("%Y-%m-%d"), d.strftime("%d/%m/%Y"), d.strftime("%b %d %Y")][k]
order_date = [fmt(d, k) for d, k in zip(dates, fmts)]

# amounts: positive, 10 negatives (returns), 25 nulls (disjoint sets)
amount = np.round(rng.uniform(5, 500, N), 2)
idx = rng.permutation(N)
neg_idx, null_idx = idx[:N_NEG], idx[N_NEG:N_NEG + N_NULL]
amount[neg_idx] = -amount[neg_idx]
amount = amount.astype(object)
amount[null_idx] = None

df = pd.DataFrame(dict(order_id=order_id, customer_id=customer_id, region=region,
                       order_date=order_date, product_category=product_category,
                       amount=amount, quantity=quantity, status=status))

# duplicates: 15 rows take the order_id of another row (id repeats, rest of the row differs)
dup_targets = rng.choice(N, N_DUP, replace=False)
sources = rng.choice(np.setdiff1d(np.arange(N), dup_targets), N_DUP, replace=False)
df.loc[dup_targets, "order_id"] = df.loc[sources, "order_id"].values

path = os.path.join(BRONZE, "transactions_raw.csv")
df.to_csv(path, index=False)

print("total rows:", len(df))
print("null amount:", df["amount"].isna().sum())
print("duplicate order_id rows:", len(df) - df["order_id"].nunique())
print("negative amounts:", int((pd.to_numeric(df['amount']) < 0).sum()))
print("date formats:", sorted({("ISO" if "-" in s else "DMY" if "/" in s else "MON") for s in df["order_date"]}))
print("saved:", path)
