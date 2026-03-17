import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# ======================
# Connexion DB
# ======================
engine = create_engine("postgresql+psycopg2://postgres:assia123@localhost:5432/superstoree_db")

# ======================
# Load data
# ======================
df_orders = pd.read_sql("SELECT * FROM orders", engine)
df_products = pd.read_sql("SELECT * FROM products", engine)
df_regions = pd.read_sql("SELECT * FROM regions", engine)

# ======================
# Merge
# ======================
df = df_orders.merge(df_products, on="product_name", how="left")
df = df.merge(df_regions[['customer_id','region_name']], on="customer_id", how="left")

# ======================
# Columns dérivées
# ======================
df['order_date'] = pd.to_datetime(df['order_date'])
df['year'] = df['order_date'].dt.year
df['month'] = df['order_date'].dt.month

# ======================
# SIDEBAR FILTERS
# ======================
st.sidebar.header("Filtres")

# Région
region_filter = st.sidebar.multiselect(
    "Choisir Région",
    options=df['region_name'].dropna().unique(),
    default=df['region_name'].dropna().unique()
)

# Catégorie
category_filter = st.sidebar.multiselect(
    "Choisir Catégorie",
    options=df['category'].dropna().unique(),
    default=df['category'].dropna().unique()
)

# Année
year_filter = st.sidebar.multiselect(
    "Choisir Année",
    options=df['year'].unique(),
    default=df['year'].unique()
)

# ======================
# Apply Filters
# ======================
df_filtered = df[
    (df['region_name'].isin(region_filter)) &
    (df['category'].isin(category_filter)) &
    (df['year'].isin(year_filter))
]

# ======================
# Metrics
# ======================
st.title("Dashboard Sales")

total_sales = df_filtered['sales'].sum()
total_profit = df_filtered['marge'].sum()

# حساب Profit Margin
if total_sales != 0:
    profit_margin = (total_profit / total_sales) * 100
else:
    profit_margin = 0

# عرض KPIs فـ ligne وحدة
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", round(total_sales, 2))
col2.metric("Total Profit", round(total_profit, 2))
col3.metric("Average Profit Margin (%)", round(profit_margin, 2))

# ======================
# Charts
# ======================
st.subheader("Sales par catégorie")
sales_cat = df_filtered.groupby('category')['sales'].sum()
st.bar_chart(sales_cat)
# KPIs
total_sales = df_filtered['sales'].sum()
total_profit = df_filtered['marge'].sum()
profit_margin = (total_profit / total_sales) * 100

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", round(total_sales, 2))
col2.metric("Total Profit", round(total_profit, 2))
col3.metric("Profit Margin (%)", round(profit_margin, 2))

st.subheader("Sales par région")
sales_reg = df_filtered.groupby('region_name')['sales'].sum()
st.bar_chart(sales_reg)

st.subheader("Sales dans le temps")
sales_time = df_filtered.groupby('month')['sales'].sum()
st.line_chart(sales_time)
st.subheader("Sales dans le temps")

sales_time = df_filtered.groupby('month')['sales'].sum()

st.line_chart(sales_time)
st.subheader("Top 10 Clients")

top_clients = df_filtered.groupby('customer_id')['sales'].sum()
top_clients = top_clients.sort_values(ascending=False).head(10)

st.bar_chart(top_clients)