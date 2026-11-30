from flask import Flask, render_template
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

# Create folder for graphs
os.makedirs("static/images", exist_ok=True)

# Read dataset
df = pd.read_csv("data/sales_data.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"])

# -------------------------
# Graph 1 - Sales by Region
# -------------------------
plt.figure(figsize=(6,4))
df.groupby("Region")["Sales"].sum().plot(kind="bar", color="skyblue")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("static/images/region_sales.png")
plt.close()

# -------------------------
# Graph 2 - Category Sales
# -------------------------
plt.figure(figsize=(6,6))
df.groupby("Category")["Sales"].sum().plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.ylabel("")
plt.title("Category-wise Sales")
plt.tight_layout()
plt.savefig("static/images/category_sales.png")
plt.close()

# -------------------------
# Graph 3 - Monthly Sales
# -------------------------
df["Month"] = df["Order Date"].dt.month_name()

month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

monthly = df.groupby("Month")["Sales"].sum().reindex(month_order)

plt.figure(figsize=(9,4))
monthly.plot(marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("static/images/monthly_sales.png")
plt.close()


@app.route("/")
def home():

    total_sales = round(df["Sales"].sum(),2)
    total_profit = round(df["Profit"].sum(),2)
    total_orders = len(df)

    data = df.head(20).to_dict(orient="records")

    return render_template(
        "index.html",
        total_sales=total_sales,
        total_profit=total_profit,
        total_orders=total_orders,
        data=data
    )

if __name__=="__main__":
    app.run(debug=True)