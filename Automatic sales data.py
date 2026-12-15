import pandas as pd
import random

customers = [
    "Rahul Sharma", "Priya Singh", "Aman Yadav",
    "Neha Kapoor", "Mohit Verma", "Anjali Gupta"
]

cities = [
    "Delhi", "Mumbai", "Lucknow",
    "Jaipur", "Chandigarh"
]

products = {
    "Kurti": ("Women Wear", 799, 500),
    "Gown": ("Women Wear", 2499, 1800),
    "Saree": ("Traditional", 1999, 1400),
    "Jeans": ("Men Wear", 1499, 1000),
    "Shirt": ("Men Wear", 899, 550),
    "T-Shirt": ("Men Wear", 599, 350)
}


data = []

for order_id in range(1001, 1051):

    product = random.choice(list(products.keys()))

    category, unit_price, cost_price = products[product]

    data.append([
        order_id,
        random.choice(customers),
        random.choice(cities),
        product,
        category,
        random.randint(1, 5),
        unit_price,
        cost_price
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Order_ID",
        "Customer_Name",
        "City",
        "Product",
        "Category",
        "Quantity",
        "Unit_Price",
        "Cost_Price"
    ]
)

# print(df.head())
# print(len(df))
print(df.head(50))
df.to_excel("sales_data.xlsx", index=False)
print("Sales data has been generated and saved to 'sales_data.xlsx'.")

df = pd.read_excel("sales_data.xlsx")
df["revenue"] = df["Quantity"] * df["Unit_Price"]
df.to_excel("sales_data.xlsx", index=False)
print(df.head(50))

# df = pd.read_excel("sales_data.xlsx")
# df["profit"] = (df["Unit_Price"] - df["Cost_Price"]) * df["Quantity"]
# df.to_excel("sales_data.xlsx", index=False)
# print(df.head(50))

# x=df.groupby("Customer_Name")["Cost_Price"].sum()
# print(x)
# print(df.shape)
# print(df.size)
# print(df.info)
# print(df.describe)
# V=df["Revenue"].sum()
# print(V)
# df.to_excel("Sales.xlsx",index=False)
# print("successfully")
# F=df.groupby("Revenue")["City"].sum()
# print(F)
# G=df.groupby("Product")["Revenue"].sum()
# print(G)
