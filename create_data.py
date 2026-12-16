import pandas as pd
import random

products = {"Laptop": 50000, "Mobile": 15000, "Headphones": 2000,
            "Keyboard": 800, "Mouse": 500}

rows = []
for i in range(1, 101):
    product = random.choice(list(products))
    qty = random.randint(1, 5)
    month = random.randint(1, 12)
    rows.append([i, f"2026-{month:02d}-15", product, qty, products[product] * qty])

df = pd.DataFrame(rows, columns=["order_id", "date", "product", "quantity", "amount"])
df.to_csv("sales.csv", index=False)
print("sales.csv created")