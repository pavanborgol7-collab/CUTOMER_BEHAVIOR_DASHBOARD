from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="CustomerIQ", page_icon="📈", layout="wide")


@st.cache_data
def load_data():
    # Path relative to this file, so it works locally and on the server
    return pd.read_csv(Path(__file__).parent / "customer_shopping_behavior.csv")


df = load_data()

st.title("Customer Behaviour Analytics")
st.write("Welcome to CustomerIQ")

# Sidebar filters (nothing selected means "all")
st.sidebar.header("Filters")
filtered = df
for col in ["Gender", "Category", "Season", "Subscription Status"]:
    picked = st.sidebar.multiselect(col, sorted(df[col].unique()))
    if picked:
        filtered = filtered[filtered[col].isin(picked)]

if filtered.empty:
    st.warning("No records match these filters.")
    st.stop()

amount = "Purchase Amount (USD)"
c1, c2, c3, c4 = st.columns(4)
c1.metric("Customers", f"{filtered['Customer ID'].nunique():,}")
c2.metric("Total Sales", f"${filtered[amount].sum():,.0f}")
c3.metric("Average Purchase", f"${filtered[amount].mean():,.2f}")
c4.metric("Average Rating", f"{filtered['Review Rating'].mean():.2f}")

left, right = st.columns(2)
for box, col in [(left, "Category"), (right, "Season"),
                 (left, "Gender"), (right, "Payment Method")]:
    data = filtered.groupby(col, as_index=False)[amount].sum()
    box.plotly_chart(px.bar(data, x=col, y=amount, title=f"Sales by {col}"))

st.subheader("Dataset Preview")
st.dataframe(filtered.head(20))
st.write("Filtered Records:", len(filtered))
st.write("Total Columns:", len(df.columns))