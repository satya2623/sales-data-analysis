import pandas as pd
import sqlite3

# 1. CSV load
df = pd.read_csv("sales.csv")

# 2. Clean
df = df.dropna().drop_duplicates()
df["month"] = pd.to_datetime(df["date"]).dt.month

# 3. SQLite lo store
conn = sqlite3.connect("sales.db")
df.to_sql("sales", conn, if_exists="replace", index=False)

# 4. SQL queries
top = pd.read_sql("""
    SELECT product, SUM(amount) AS total
    FROM sales
    GROUP BY product
    ORDER BY total DESC
    LIMIT 5
""", conn)
print("Top products:")
print(top)

monthly = pd.read_sql("""
    SELECT month, SUM(amount) AS revenue
    FROM sales
    GROUP BY month
    ORDER BY month
""", conn)
print("\nMonthly revenue:")
print(monthly)

import matplotlib.pyplot as plt

# Chart 1: Top products
top.plot(kind="bar", x="product", y="total", legend=False, color="steelblue")
plt.title("Top Products by Sales")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("top_products.png")
plt.close()

# Chart 2: Monthly revenue
monthly.plot(kind="line", x="month", y="revenue", marker="o", legend=False)
plt.title("Monthly Revenue")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("monthly_revenue.png")
plt.close()

print("Charts saved!")