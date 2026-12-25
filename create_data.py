import pandas as pd

data = {
    "order_id": ["ORD001", "ORD002", "ORD003", "ORD004", "ORD005"],
    "order_date": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04", "2026-01-05"],
    "region": ["North", "South", "East", "West", "North"],
    "category": ["Electronics", "Clothing", "Home", "Stationery", "Clothing"],
    "product": ["Headphones", "Jeans", "Mixer", "Backpack", "T-Shirt"],
    "quantity": [2, 3, 1, 2, 4],
    "unit_price": [1800, 1400, 2600, 1100, 500],
    "unit_cost": [1100, 750, 1650, 620, 220],
    "sales": [3600, 4200, 2600, 2200, 2000],
    "profit": [1400, 1950, 950, 960, 1120],
    "payment_method": ["UPI", "Card", "Cash", "UPI", "Card"]
}

df = pd.DataFrame(data)
df.to_csv("retail_sales.csv", index=False)

print("Retail dataset created!")
print(df.shape)
