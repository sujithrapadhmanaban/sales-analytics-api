import pandas as pd

data = [
    {"product_name": "pen", "amount": 50, "quantity": 2},
    {"product_name": "book", "amount": 100, "quantity": 1},
    {"product_name": "pen", "amount": 50, "quantity": 3},
]

df = pd.DataFrame(data)

print("DataFrame:")
print(df)

print("\nTotal Amount:")
df["total"] = df["amount"] * df["quantity"]
print(df["total"].sum())

print("\nGroup By Product:")
print(df.groupby("product_name")["total"].sum())