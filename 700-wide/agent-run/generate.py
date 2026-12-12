"""Generate 500 raw course-completion events, with the agreed mess.

Mess injected:
  * 10 exact duplicate rows (2% of 500), same event_id
  * ~4% null completion_pct
  * event_date in three formats: 2024-MM-DD, MM/DD/YYYY, Month DD YYYY
  * status split 70/20/10 (completed / in_progress / dropped)

Output: raw/course_events_raw.csv (the source extract; pipeline.py lands it as-is).
Fixed seed, so the file is identical on every run.
"""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 42
N_UNIQUE = 490          # unique events
N_DUPLICATES = 10       # 490 + 10 = 500 raw rows; 10 / 500 = 2%
NULL_RATE = 0.04
START, END = date(2024, 1, 1), date(2024, 6, 30)
CATEGORIES = ["Data", "Engineering", "Design", "Business", "Security"]
# 70/20/10 split of 490 unique events: 343 / 98 / 49
STATUSES = ["completed"] * 343 + ["in_progress"] * 98 + ["dropped"] * 49
HEADER = [
    "event_id",
    "student_id",
    "event_date",
    "course_category",
    "completion_pct",
    "time_spent_minutes",
    "status",
]

BASE = Path(__file__).resolve().parent
RAW_PATH = BASE / "raw" / "course_events_raw.csv"


def format_date(d: date, style: str) -> str:
    if style == "iso":
        return d.strftime("%Y-%m-%d")
    if style == "us":
        return d.strftime("%m/%d/%Y")
    return d.strftime("%B %d %Y")  # "Month DD YYYY", e.g. "March 05 2024"


def build_rows(rng: random.Random) -> list[list[str]]:
    event_ids = rng.sample(range(10000, 100000), N_UNIQUE)
    statuses = STATUSES[:]
    rng.shuffle(statuses)
    null_idx = set(rng.sample(range(N_UNIQUE), round(NULL_RATE * N_UNIQUE)))  # 20 rows
    span_days = (END - START).days

    rows = []
    for i in range(N_UNIQUE):
        d = START + timedelta(days=rng.randint(0, span_days))
        style = rng.choice(["iso", "us", "long"])
        pct = "" if i in null_idx else f"{rng.uniform(0, 100):.1f}"
        rows.append(
            [
                f"EVT-{event_ids[i]}",
                str(rng.randint(1000, 9999)),
                format_date(d, style),
                rng.choice(CATEGORIES),
                pct,
                str(rng.randint(10, 480)),
                statuses[i],
            ]
        )

    # Exact duplicates of existing rows, shuffled into the file.
    rows.extend(rng.sample(rows, N_DUPLICATES))
    rng.shuffle(rows)
    return rows


def main() -> None:
    rng = random.Random(SEED)
    rows = build_rows(rng)

    RAW_PATH.parent.mkdir(parents=True, exist_ok=True)
    with RAW_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(rows)

    unique_ids = len({r[0] for r in rows})
    nulls = sum(1 for r in rows if r[4] == "")
    statuses = {s: sum(1 for r in rows if r[6] == s) for s in ("completed", "in_progress", "dropped")}
    print(f"Wrote {len(rows)} rows to {RAW_PATH}")
    print(f"  unique event_id: {unique_ids}  (duplicate rows: {len(rows) - unique_ids})")
    print(f"  null completion_pct: {nulls} ({nulls / len(rows):.1%})")
    print(f"  status counts: {statuses}")


if __name__ == "__main__":
    main()
