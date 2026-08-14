import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Sales Business Dashboard",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("data/Superstore.csv", encoding="latin1")

# Date conversion
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

# Create date columns
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Year_Month"] = df["Order Date"].dt.to_period("M").astype(str)

# -----------------------------
# Title
# -----------------------------
st.title("📊 Sales Business Insights Dashboard")
st.markdown("### Superstore Sales Data Analysis")

# -----------------------------
# KPIs
# -----------------------------
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_quantity = df["Quantity"].sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Sales", f"${total_sales:,.2f}")
col2.metric("📈 Total Profit", f"${total_profit:,.2f}")
col3.metric("🛒 Total Orders", f"{total_orders:,}")
col4.metric("📦 Quantity Sold", f"{total_quantity:,}")

st.divider()

# -----------------------------
# Monthly Sales Trend
# -----------------------------
monthly_sales = (
    df.groupby("Year_Month")["Sales"]
    .sum()
    .reset_index()
)

fig1, ax1 = plt.subplots(figsize=(12, 5))

sns.lineplot(
    data=monthly_sales,
    x="Year_Month",
    y="Sales",
    marker="o",
    ax=ax1
)

ax1.set_title("Monthly Sales Trend")
ax1.set_xlabel("Month")
ax1.set_ylabel("Sales")
plt.xticks(rotation=45)

st.pyplot(fig1)

# -----------------------------
# Region & Category
# -----------------------------
col1, col2 = st.columns(2)

with col1:

    region_sales = (
        df.groupby("Region")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    fig2, ax2 = plt.subplots(figsize=(7, 5))

    sns.barplot(
        x=region_sales.index,
        y=region_sales.values,
        ax=ax2
    )

    ax2.set_title("Sales by Region")
    ax2.set_xlabel("Region")
    ax2.set_ylabel("Sales")

    st.pyplot(fig2)


with col2:

    category_sales = (
        df.groupby("Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    fig3, ax3 = plt.subplots(figsize=(7, 5))

    sns.barplot(
        x=category_sales.index,
        y=category_sales.values,
        ax=ax3
    )

    ax3.set_title("Sales by Category")
    ax3.set_xlabel("Category")
    ax3.set_ylabel("Sales")

    st.pyplot(fig3)

# -----------------------------
# Top 10 Products
# -----------------------------
st.subheader("🏆 Top 10 Products by Sales")

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig4, ax4 = plt.subplots(figsize=(12, 6))

sns.barplot(
    x=top_products.values,
    y=top_products.index,
    ax=ax4
)

ax4.set_title("Top 10 Products by Sales")
ax4.set_xlabel("Sales")
ax4.set_ylabel("Product")

st.pyplot(fig4)

# -----------------------------
# Profit by Region
# -----------------------------
st.subheader("💵 Profit by Region")

region_profit = (
    df.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

fig5, ax5 = plt.subplots(figsize=(10, 5))

sns.barplot(
    x=region_profit.index,
    y=region_profit.values,
    ax=ax5
)

ax5.set_title("Profit by Region")
ax5.set_xlabel("Region")
ax5.set_ylabel("Profit")

st.pyplot(fig5)

# -----------------------------
# Business Insights
# -----------------------------
st.subheader("💡 Key Business Insights")

best_region = (
    df.groupby("Region")["Sales"]
    .sum()
    .idxmax()
)

best_category = (
    df.groupby("Category")["Sales"]
    .sum()
    .idxmax()
)

best_product = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .idxmax()
)

most_profitable_region = (
    df.groupby("Region")["Profit"]
    .sum()
    .idxmax()
)

profit_margin = (total_profit / total_sales) * 100

st.write(f"• **Best Sales Region:** {best_region}")
st.write(f"• **Best Sales Category:** {best_category}")
st.write(f"• **Top-Selling Product:** {best_product}")
st.write(f"• **Most Profitable Region:** {most_profitable_region}")
st.write(f"• **Overall Profit Margin:** {profit_margin:.2f}%")

st.divider()

st.caption("Sales Data Analysis & Business Insights Dashboard | Data Science Minor Project")