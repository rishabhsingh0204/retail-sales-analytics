
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Retail Analytics",
    page_icon="📊",
    layout="wide"
)

df = pd.read_csv("retail_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

st.title("📊 Retail Sales Analytics Dashboard")
st.caption("Business Performance | Data Analytics Project")

# Sidebar
st.sidebar.title("Filters")

regions = st.sidebar.multiselect(
    "Region",
    df["region"].unique(),
    default=df["region"].unique()
)

categories = st.sidebar.multiselect(
    "Category",
    df["category"].unique(),
    default=df["category"].unique()
)

data = df[
    (df["region"].isin(regions)) &
    (df["category"].isin(categories))
]

# KPIs
revenue = data["sales"].sum()
profit = data["profit"].sum()
orders = data["order_id"].nunique()
margin = profit / revenue * 100 if revenue else 0

a, b, c, d = st.columns(4)
a.metric("Revenue", f"₹{revenue:,.0f}")
b.metric("Profit", f"₹{profit:,.0f}")
c.metric("Orders", orders)
d.metric("Profit Margin", f"{margin:.2f}%")

st.divider()

# Charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Category-wise Revenue")
    chart = data.groupby("category", as_index=False)["sales"].sum()
    fig = px.bar(chart, x="category", y="sales", color="category")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Regional Sales")
    chart = data.groupby("region", as_index=False)["sales"].sum()
    fig = px.pie(chart, names="region", values="sales", hole=0.4)
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Sales Transactions")
st.dataframe(data, use_container_width=True)

st.success("Dashboard loaded successfully!")

