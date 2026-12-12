# K 7.W.6 — Serve the data (notes)

Artefact: `700-wide/kata-workspace/app.py` (Streamlit, reads both gold parquet files). Draft, write mode.

## Run
```
cd 700-wide/kata-workspace
../../.venv/bin/python -m streamlit run app.py
```
Paths are resolved from `app.py` itself, so the working directory does not matter (kata Tip 1).

## What it does
- Sidebar date range; default = last 30 days **ending at the newest date in the data** (2024-12-31), not today.
- Two metric cards: Total Revenue (sum), Average Returns Rate (mean of daily %).
- Chart 1: grouped bar, revenue by region, colour = product category.
- Chart 2: line, returns_rate_pct over time.
- Caption: "Data last updated: <max order_date>".

## Checked (by the tutor, headless via `streamlit.testing.AppTest`, no browser)
| Range | Total Revenue | Avg Returns Rate | Independent pandas check |
|---|---|---|---|
| 2024-12-02 .. 12-31 (default) | 5,630.44 | 17.50 % | match |
| 2024-01-02 .. 12-31 (full year) | 89,416.38 | 15.86 % | revenue matches silver-completed sum from gold-verify |

- All 4 regions present in the default window; revenue varies (East 722.83, North 2582.37, South 1326.44, West 998.80), so bars are not flat (kata step 2).
- Returns line is not flat at 0 (step 3): daily values vary, window mean 17.50 %.
- No exceptions in the app run; empty-range and half-picked range are handled.

## Not done / open
- **No screenshot** and no visual check of the rendered charts: nobody has opened the page in a browser yet. Run it, look at it, and take the screenshot (kata step 5).
- Kata step 5 comment ("one thing I would change") is yours to write. Candidates I noticed, not decisions:
  - the "Average Returns Rate" is a mean of daily percentages, not returned/total over the window (days with 1 order weigh as much as busy days; 27 days sit at 100 % per gold-verify.md);
  - Total Revenue includes the 8 negative rows from the bronze quirk (K 7.W.2/7.W.4), so it understates;
  - the 30-day window is a sparse sample (~20 dates with orders in it).
- Notebook inline equivalents (`fig.show()` cells) not added to `pipeline-kata.ipynb`.
- Copy to `artefacts/700-wide/` skipped: `modules/` is read-only here.
- Streamlit 1.68.0 / plotly 7.2.0 in the repo `.venv`; unpinned.
- Code written by the tutor, not by a DIAL/chat run of the kata prompt; not AI-compared.
