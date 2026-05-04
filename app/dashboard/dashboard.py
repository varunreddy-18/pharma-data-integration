import sys
from pathlib import Path

# Add parent directories to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

import streamlit as st
import pandas as pd
from app.config.db_config import get_connection

st.set_page_config(page_title="Pharma Dashboard", layout="wide")

# -------------------------------
# Custom Styling (Premium Look)
# -------------------------------
st.markdown("""
    <style>
    .main {background-color: #f5f7fa;}
    .block-container {padding-top: 2rem;}
    </style>
""", unsafe_allow_html=True)

st.title("💊 Pharmacy Sales Dashboard")

# -------------------------------
# DB fetch function
# -------------------------------
def fetch_data(query):
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("🔎 Filters")

# Date filter
date_query = "SELECT MIN(sale_date) as min_date, MAX(sale_date) as max_date FROM sales"
date_df = fetch_data(date_query)

start_date = st.sidebar.date_input("Start Date", date_df["min_date"][0])
end_date = st.sidebar.date_input("End Date", date_df["max_date"][0])

# City filter
city_df = fetch_data("SELECT DISTINCT city FROM customers")
cities = st.sidebar.multiselect("Select Cities", city_df["city"])

# Product filter
product_df = fetch_data("SELECT DISTINCT product_name FROM medicines")
products = st.sidebar.multiselect("Select Products", product_df["product_name"])

# -------------------------------
# Build WHERE clause dynamically
# -------------------------------
filters = f"WHERE sale_date BETWEEN '{start_date}' AND '{end_date}'"

if cities:
    city_list = "', '".join(cities)
    filters += f" AND c.city IN ('{city_list}')"

if products:
    product_list = "', '".join(products)
    filters += f" AND m.product_name IN ('{product_list}')"

# -------------------------------
# KPI Metrics
# -------------------------------
kpi_query = f"""
SELECT 
    SUM(s.total_sales) as revenue,
    COUNT(*) as orders,
    AVG(s.total_sales) as avg_order
FROM sales s
JOIN customers c ON s.customer_id = c.customer_id
JOIN medicines m ON s.medicine_id = m.medicine_id
{filters}
"""

kpi_df = fetch_data(kpi_query)

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Revenue", f"{int(kpi_df['revenue'][0]):,}")
col2.metric("📦 Total Orders", int(kpi_df['orders'][0]))
col3.metric("📊 Avg Order Value", f"{int(kpi_df['avg_order'][0]):,}")

st.markdown("---")

# -------------------------------
# Top Products
# -------------------------------
st.subheader("🏆 Top Products")

query1 = f"""
SELECT m.product_name, SUM(s.total_sales) AS revenue
FROM sales s
JOIN medicines m ON s.medicine_id = m.medicine_id
JOIN customers c ON s.customer_id = c.customer_id
{filters}
GROUP BY m.product_name
ORDER BY revenue DESC
LIMIT 5
"""

df_top = fetch_data(query1)

st.bar_chart(df_top.set_index("product_name"))

# -------------------------------
# Sales by City
# -------------------------------
st.subheader("🌍 Sales by City")

query2 = f"""
SELECT c.city, SUM(s.total_sales) AS revenue
FROM sales s
JOIN customers c ON s.customer_id = c.customer_id
JOIN medicines m ON s.medicine_id = m.medicine_id
{filters}
GROUP BY c.city
ORDER BY revenue DESC
LIMIT 10
"""

df_city = fetch_data(query2)

st.bar_chart(df_city.set_index("city"))

# -------------------------------
# Monthly Trend
# -------------------------------
st.subheader("📅 Monthly Sales Trend")

query3 = f"""
SELECT DATE_FORMAT(sale_date, '%Y-%m') AS month,
       SUM(total_sales) AS revenue
FROM sales s
JOIN customers c ON s.customer_id = c.customer_id
JOIN medicines m ON s.medicine_id = m.medicine_id
{filters}
GROUP BY month
ORDER BY month
"""

df_month = fetch_data(query3)

st.line_chart(df_month.set_index("month"))