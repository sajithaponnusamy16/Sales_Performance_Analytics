import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output folders
os.makedirs("images", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# Read Dataset
df = pd.read_csv("data/sales_data.csv")

print("=" * 60)
print("        SALES PERFORMANCE ANALYSIS")
print("=" * 60)

# ----------------------------
# Display Dataset
# ----------------------------
print("\nFirst 5 Records")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

# ----------------------------
# Data Cleaning
# ----------------------------
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

# Convert Order Date
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Month
df["Month"] = df["Order Date"].dt.month_name()

# ----------------------------
# Total Sales
# ----------------------------
total_sales = df["Sales"].sum()

# Total Profit
total_profit = df["Profit"].sum()

# Total Orders
total_orders = len(df)

print("\n==============================")
print("Business Summary")
print("==============================")

print("Total Sales :", round(total_sales,2))
print("Total Profit:", round(total_profit,2))
print("Total Orders:", total_orders)

# ----------------------------
# Sales by Region
# ----------------------------
print("\nSales by Region")

region_sales = df.groupby("Region")["Sales"].sum()

print(region_sales)

plt.figure(figsize=(8,5))
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("images/region_sales.png")
plt.close()

# ----------------------------
# Sales by Category
# ----------------------------
print("\nSales by Category")

category_sales = df.groupby("Category")["Sales"].sum()

print(category_sales)

plt.figure(figsize=(6,6))
category_sales.plot(kind="pie",autopct="%1.1f%%")
plt.ylabel("")
plt.title("Category Wise Sales")
plt.savefig("images/category_sales.png")
plt.close()

# ----------------------------
# Top 10 Products
# ----------------------------
print("\nTop Products")

top_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(10)

print(top_products)

plt.figure(figsize=(10,5))
top_products.plot(kind="bar")
plt.title("Top 10 Products")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("images/top_products.png")
plt.close()

# ----------------------------
# Monthly Sales
# ----------------------------
monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(10,5))
monthly_sales.plot(marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("images/monthly_sales.png")
plt.close()

# ----------------------------
# Top 10 Customers
# ----------------------------
print("\nTop Customers")

top_customers = df.groupby("Customer")["Sales"].sum().sort_values(ascending=False).head(10)

print(top_customers)

# ----------------------------
# Highest Profit Category
# ----------------------------
profit_category = df.groupby("Category")["Profit"].sum()

print("\nProfit by Category")

print(profit_category)

# ----------------------------
# Summary Report
# ----------------------------
summary = pd.DataFrame({
    "Total Sales":[total_sales],
    "Total Profit":[total_profit],
    "Total Orders":[total_orders],
    "Average Sales":[df["Sales"].mean()],
    "Average Profit":[df["Profit"].mean()]
})

summary.to_csv("reports/summary_report.csv",index=False)

print("\nSummary Report Saved Successfully!")

print("\nImages Saved Successfully!")

print("\nProject Completed Successfully!")