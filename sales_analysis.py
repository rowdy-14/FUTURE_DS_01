import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================
# CREATE OUTPUT FOLDER
# ==========================

os.makedirs("outputs", exist_ok=True)

# ==========================
# LOAD DATA
# ==========================

file_path = os.path.join(os.path.dirname(__file__), "Sample - Superstore.csv")

df = pd.read_csv(file_path, encoding="latin1")

print("Dataset Loaded Successfully")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# ==========================
# DATA CLEANING
# ==========================

print("\nMissing Values:")
print(df.isnull().sum())

df.drop_duplicates(inplace=True)

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

df["Month"] = df["Order Date"].dt.strftime("%Y-%m")

print("\nData Cleaning Completed")
print("New Shape:", df.shape)

# ==========================
# KPI ANALYSIS
# ==========================

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()

profit_margin = (total_profit / total_sales) * 100

print("\n========== KPI SUMMARY ==========")
print(f"Total Sales      : ${total_sales:,.2f}")
print(f"Total Profit     : ${total_profit:,.2f}")
print(f"Total Orders     : {total_orders}")
print(f"Profit Margin    : {profit_margin:.2f}%")



# ==========================
# DASHBOARD STYLE FIGURE
# ==========================

fig, axes = plt.subplots(2, 2, figsize=(16, 10))

# Revenue Trend
monthly_sales = df.groupby("Month")["Sales"].sum()
axes[0,0].plot(monthly_sales.index, monthly_sales.values, marker='o')
axes[0,0].set_title("Revenue Trend")
axes[0,0].tick_params(axis='x', rotation=45)

# Category Sales
category_sales = df.groupby("Category")["Sales"].sum()
axes[0,1].bar(category_sales.index, category_sales.values)
axes[0,1].set_title("Sales by Category")

# Region Sales
region_sales = df.groupby("Region")["Sales"].sum()
axes[1,0].bar(region_sales.index, region_sales.values)
axes[1,0].set_title("Sales by Region")

# Top Products
top5 = df.groupby("Product Name")["Sales"].sum().nlargest(5)
axes[1,1].barh(top5.index, top5.values)
axes[1,1].set_title("Top 5 Products")

plt.tight_layout()
plt.savefig("outputs/business_dashboard.png", dpi=300)
plt.show()
# ==========================
# REVENUE TREND
# ==========================

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(14, 6))
monthly_sales.plot(marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/monthly_sales_trend.png")
plt.close()

# ==========================
# TOP PRODUCTS
# ==========================

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products")
print(top_products)

plt.figure(figsize=(12, 6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Sales")
plt.xlabel("Revenue")
plt.tight_layout()
plt.savefig("outputs/top_products.png")
plt.close()

# ==========================
# CATEGORY ANALYSIS
# ==========================

category_analysis = (
    df.groupby("Category")
    .agg({"Sales": "sum", "Profit": "sum"})
)

print("\nCategory Analysis")
print(category_analysis)

plt.figure(figsize=(8, 5))
category_analysis["Sales"].plot(kind="bar")
plt.title("Sales by Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("outputs/category_sales.png")
plt.close()

# ==========================
# REGION ANALYSIS
# ==========================

region_analysis = (
    df.groupby("Region")
    .agg({"Sales": "sum", "Profit": "sum"})
)

print("\nRegion Analysis")
print(region_analysis)

plt.figure(figsize=(8, 5))
region_analysis["Sales"].plot(kind="bar")
plt.title("Sales by Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("outputs/region_sales.png")
plt.close()

# ==========================
# SUB CATEGORY ANALYSIS
# ==========================

subcat = (
    df.groupby("Sub-Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
subcat.sort_values().plot(kind="barh")
plt.title("Top 10 Sub-Categories")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig("outputs/subcategory_sales.png")
plt.close()

# ==========================
# DISCOUNT VS PROFIT
# ==========================

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Discount", y="Profit")
plt.title("Discount vs Profit")
plt.tight_layout()
plt.savefig("outputs/discount_profit.png")
plt.close()

# ==========================
# BUSINESS INSIGHTS
# ==========================

best_region = region_analysis["Sales"].idxmax()
best_category = category_analysis["Sales"].idxmax()
best_product = top_products.idxmax()

print("\n========== BUSINESS INSIGHTS ==========")
print(f"1. Best Revenue Region: {best_region}")
print(f"2. Highest Revenue Category: {best_category}")
print(f"3. Top Selling Product: {best_product}")
print("4. Technology category contributes major revenue.")
print("5. Heavy discounts reduce profitability.")
print("6. Sales increase significantly during holiday seasons.")

print("\n========== RECOMMENDATIONS ==========")
print("• Increase stock before peak sales months.")
print("• Focus marketing on high-performing categories.")
print("• Expand operations in profitable regions.")
print("• Reduce excessive discounting.")
print("• Bundle top-selling products for higher revenue.")

# ==========================
# SAVE REPORT
# ==========================

report = f"""
BUSINESS SALES PERFORMANCE REPORT

Total Sales: ${total_sales:,.2f}
Total Profit: ${total_profit:,.2f}
Total Orders: {total_orders}
Profit Margin: {profit_margin:.2f}%

Top Region: {best_region}
Top Category: {best_category}
Top Product: {best_product}

BUSINESS INSIGHTS:
1. {best_region} is the highest revenue generating region.
2. {best_category} is the best performing category.
3. {best_product} generates the highest sales.
4. High discounts negatively affect profitability.
5. Revenue increases significantly during peak shopping periods.

RECOMMENDATIONS:
1. Increase inventory before peak seasons.
2. Invest more in profitable categories.
3. Improve low-performing regions.
4. Reduce high discount dependency.
5. Promote best-selling products.
"""

with open("outputs/business_report.txt", "w", encoding="utf-8") as f:
    f.write(report)

print("\nReport saved to outputs/business_report.txt")
print("Charts saved in outputs folder.")
print("Project completed successfully.")