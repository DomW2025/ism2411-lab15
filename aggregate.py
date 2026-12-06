
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned sales dataset
df = pd.read_csv("data/clean_sales.csv")

# Prepare dates and chart folders
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df = df.dropna(subset=["order_date"])
df["month"] = df["order_date"].dt.month

# ==================================================
# EXERCISE 1: Revenue by Region
# ==================================================

region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

print("\nEXERCISE 1: Revenue by Region")
print(region_revenue)

top_region = region_revenue.iloc[0]
print(f"Top region: {top_region['region']} with ${top_region['revenue']:,.2f} in revenue.")

plt.figure(figsize=(9, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"])
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# ==================================================
# EXERCISE 2: Monthly Revenue Trend
# ==================================================

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)

average_monthly = monthly_revenue.mean()
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
percent_above_average = ((peak_revenue - average_monthly) / average_monthly) * 100

print("\nEXERCISE 2: Monthly Revenue")
print(monthly_revenue)
print(f"Peak month: {peak_month}")
print(f"Peak revenue: ${peak_revenue:,.2f}")
print(f"Percentage above average: {percent_above_average:.2f}%")

plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(True)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

# ==================================================
# EXERCISE 3: Order Revenue Distribution
# ==================================================

print("\nEXERCISE 3: Revenue Distribution")
print(f"Median revenue: ${df['revenue'].median():,.2f}")
print(f"Mean revenue: ${df['revenue'].mean():,.2f}")

plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20, edgecolor="black")
plt.title("Distribution of Order Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

# ==================================================
# EXERCISE 4: Revenue by Product Category
# Business question: Which product categories generate
# the most revenue?
# A bar chart makes category comparisons easy.
# ==================================================

category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

print("\nEXERCISE 4: Revenue by Product Category")
print(category_revenue)

plt.figure(figsize=(9, 5))
plt.bar(category_revenue["product_category"], category_revenue["revenue"])
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# ==================================================
# EXERCISE 5: Seaborn Version of a Chart
# ==================================================

plt.figure(figsize=(9, 5))
sns.barplot(data=region_revenue, x="region", y="revenue")
plt.title("Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region_seaborn.png")
plt.show()

# ==================================================
# EXERCISE 6: Multiple Aggregations with .agg()
# ==================================================

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nEXERCISE 6: Region Summary")
print(region_summary)

most_orders = region_summary["order_count"].idxmax()
highest_average = region_summary["average_order_value"].idxmax()

print(f"Most orders: {most_orders}")
print(f"Highest average order value: {highest_average}")

print("\nAll exercises completed. Charts saved in the charts folder.")
