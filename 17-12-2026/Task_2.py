import pandas as pd

df = pd.read_csv("17-12-2026/orders.csv")
print("----------------------------------------------\n")
print("ORIGINAL ORDERS\n")
print(df)
print("----------------------------------------------\n")

print("\nMISSING VALUES\n")
print(df.isna().sum())

print("\nDUPLICATE ROWS")
print(df.duplicated())

duplicate_count = df.duplicated().sum()
missing_count = df["amount"].isna().sum()
print("----------------------------------------------\n")
print(
    f"\nMissing: amount {missing_count} | "
    f"Duplicates: {duplicate_count}"
)


df = df.drop_duplicates()

median_value = df["amount"].median()

print("\nMedian used:", median_value)
print("----------------------------------------------\n")
df["amount"] = df["amount"].fillna(median_value)

df["amount"] = pd.to_numeric(df["amount"])
df["order_id"] = df["order_id"].astype(str)

print("\nCLEANED DATA")
print(df)
print("----------------------------------------------\n")
print("\nDATA TYPES")
print(df.dtypes)
print("----------------------------------------------\n")

result = df.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count")
)

print("\nCUSTOMER ORDER SUMMARY")
print(result)
print("----------------------------------------------\n")

# =====================================
# TASK 2: MERGING DATASETS
# =====================================

customers = pd.read_csv("17-12-2026/customers.csv")

print("\nCUSTOMER DATA")
print(customers)

print("----------------------------------------------\n")
inner_join = pd.merge(
    df,
    customers,
    on="customer_id",
    how="inner"
)

print("\nINNER JOIN")
print(inner_join)

print("Inner join rows:", len(inner_join))

print("----------------------------------------------\n")
left_join = pd.merge(
    customers,
    df,
    on="customer_id",
    how="left",
    indicator=True
)

print("\nLEFT JOIN")
print(left_join)
print("----------------------------------------------\n")
no_orders = left_join[left_join["_merge"] == "left_only"]

print("\nCUSTOMERS WITHOUT ORDERS")
print(no_orders["name"].to_list())

print("----------------------------------------------\n")
outer_join = pd.merge(
    df,
    customers,
    on="customer_id",
    how="outer",
    indicator=True
)

print("\nOUTER JOIN")
print(outer_join)
print("----------------------------------------------\n")
unmatched_orders = outer_join[
    outer_join["_merge"] == "left_only"
]

print("\nORDERS WITHOUT CUSTOMER RECORD")

print(
    unmatched_orders[
        ["order_id", "customer_id", "amount"]
    ]
)

print("----------------------------------------------\n")
print("\nJOIN SUMMARY")

print("Inner join rows:", len(inner_join))
print("No orders:", ", ".join(no_orders["name"]))
print(
    "Order without customer:",
    unmatched_orders["customer_id"].to_list()
)