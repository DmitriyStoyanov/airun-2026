# K 7.W.6 — Sales Performance Dashboard (Streamlit).
# Run: streamlit run app.py   (any working directory — paths are resolved from this file)
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

GOLD = Path(__file__).resolve().parent / "gold"

st.set_page_config(page_title="Sales Performance Dashboard", layout="wide")


@st.cache_data
def load():
    sales = pd.read_parquet(GOLD / "daily_sales_by_category.parquet")
    returns = pd.read_parquet(GOLD / "returns_rate.parquet")
    sales["order_date"] = pd.to_datetime(sales["order_date"])
    returns["order_date"] = pd.to_datetime(returns["order_date"])
    return sales, returns


sales, returns = load()

st.title("Sales Performance Dashboard")

# Sidebar filter. "Last 30 days" is anchored on the newest date in the data, not on today:
# the dataset is 2024, so a today-based default would give an empty dashboard.
max_date = max(sales["order_date"].max(), returns["order_date"].max()).date()
min_date = min(sales["order_date"].min(), returns["order_date"].min()).date()
default_start = max(min_date, max_date - pd.Timedelta(days=29))

st.sidebar.header("Filters")
picked = st.sidebar.date_input(
    "Date range",
    value=(default_start, max_date),
    min_value=min_date,
    max_value=max_date,
)
if isinstance(picked, tuple) and len(picked) == 2:
    start, end = picked
else:  # user has clicked only the first date so far
    start = end = picked[0] if isinstance(picked, tuple) else picked

mask_s = sales["order_date"].between(pd.Timestamp(start), pd.Timestamp(end))
mask_r = returns["order_date"].between(pd.Timestamp(start), pd.Timestamp(end))
s, r = sales[mask_s], returns[mask_r]

if s.empty and r.empty:
    st.warning("No data in the selected date range.")
    st.stop()

# Metric cards
c1, c2 = st.columns(2)
c1.metric("Total Revenue", f"{s['total_revenue'].sum():,.2f}")
c2.metric("Average Returns Rate", f"{r['returns_rate_pct'].mean():.2f} %" if not r.empty else "n/a")

# Chart 1: revenue by region, coloured by product category
by_region = s.groupby(["region", "product_category"], as_index=False)["total_revenue"].sum()
fig1 = px.bar(
    by_region,
    x="region",
    y="total_revenue",
    color="product_category",
    barmode="group",
    title="Revenue by region",
    labels={"total_revenue": "Revenue", "region": "Region", "product_category": "Category"},
)
st.plotly_chart(fig1, width="stretch")

# Chart 2: returns rate over time
fig2 = px.line(
    r,
    x="order_date",
    y="returns_rate_pct",
    markers=True,
    title="Returns rate over time",
    labels={"returns_rate_pct": "Returns rate, %", "order_date": "Order date"},
)
st.plotly_chart(fig2, width="stretch")

st.caption(f"Data last updated: {max_date}")
