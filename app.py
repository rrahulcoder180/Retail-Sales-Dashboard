
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("cleaned_retail_sales.csv")

df = load_data()

st.title("📊 Retail Sales Insights & Business Performance")
st.markdown("Interactive analysis of the Online Retail dataset.")

# Calculate KPIs
revenue = df["TotalSales"].sum()
orders = df["InvoiceNo"].nunique()
customers = df["CustomerID"].nunique()
products_sold = df["Quantity"].sum()

# KPI cards
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Revenue", f"£{revenue:,.2f}")
c2.metric("Total Orders", f"{orders:,}")
c3.metric("Total Customers", f"{customers:,}")
c4.metric("Products Sold", f"{products_sold:,.0f}")

st.divider()

# Monthly revenue
st.subheader("Monthly Revenue Trend")

if "Month" in df.columns:
    monthly = df.groupby("Month")["TotalSales"].sum().reset_index()
    st.line_chart(monthly.set_index("Month"))

# Top products
st.subheader("Top 10 Products")

top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .nlargest(10)
    .sort_values()
)

st.bar_chart(top_products)

# Top countries
st.subheader("Top 10 Countries by Revenue")

top_countries = (
    df.groupby("Country")["TotalSales"]
    .sum()
    .nlargest(10)
    .sort_values()
)

st.bar_chart(top_countries)

# Data preview
st.subheader("Sales Data Preview")
st.dataframe(df.head(100), use_container_width=True)

st.caption("Retail Sales Analysis | Python, Pandas and Streamlit")
