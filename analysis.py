import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/superstore.csv")

print("Dataset shape:", df.shape)
print(df.head())

# -------------------------
# SALES BY CATEGORY
# -------------------------
sales_by_category = df.groupby("Category")["Sales"].sum()

plt.figure()
sales_by_category.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.savefig("outputs/sales_by_category.png")

# -------------------------
# SALES BY REGION
# -------------------------
sales_by_region = df.groupby("Region")["Sales"].sum()

plt.figure()
sales_by_region.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.savefig("outputs/sales_by_region.png")

# -------------------------
# MONTHLY SALES TREND
# -------------------------
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

monthly_sales = df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum()

plt.figure()
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.savefig("outputs/monthly_sales_trend.png")

print("All charts saved in outputs folder.")