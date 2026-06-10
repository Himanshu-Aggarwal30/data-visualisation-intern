import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("data/sales_data.csv")

print("===== E-COMMERCE SALES ANALYSIS =====")

# Data Cleaning
print("\nMissing Values:")
print(df.isnull().sum())

df = df.drop_duplicates()

# Basic Metrics
total_revenue = df["Total_Sales"].sum()
average_sale = df["Total_Sales"].mean()

print(f"\nTotal Revenue: ₹{total_revenue:,.2f}")
print(f"Average Sale Value: ₹{average_sale:,.2f}")

# Product Analysis
product_sales = (
    df.groupby("Product")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Product:")
print(product_sales)

# Region Analysis
region_sales = (
    df.groupby("Region")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Region:")
print(region_sales)

# Bar Chart
plt.figure(figsize=(8,5))
product_sales.plot(kind="bar")
plt.title("Revenue by Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("visualizations/product_sales.png")

# Pie Chart
plt.figure(figsize=(6,6))
region_sales.plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Revenue Distribution by Region")
plt.tight_layout()
plt.savefig("visualizations/region_sales.png")

print("\nCharts saved successfully.")