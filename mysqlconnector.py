import pandas as pd
import mysql.connector

# ==========================
# Read CSV File
# ==========================
csv_path = r"C:\Users\Ashish Kumar\OneDrive\Desktop\Retail Analytics Projeccts\SQL\Sales.csv"
df = pd.read_csv(csv_path)

print(f"Total Rows in CSV : {len(df)}")

# Convert pandas NaN to None so MySQL stores NULL cleanly
df = df.where(pd.notnull(df), None)

# ==========================
# MySQL Connection
# ==========================
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",
    database="retail_analytics",
)

print("✅ Connection Successful")

cursor = connection.cursor()

# ==========================
# SQL Query
# ==========================
query = """
INSERT INTO sales
(order_id, Customer_Name, City, Product, Category,
Quantity, Unit_Price, Cost_Price, Revenue, Profit)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# ==========================
# Prepare & Insert All Rows
# ==========================
def to_int_or_none(val):
    return None if val is None else int(val)

rows_to_insert = [
    (
        to_int_or_none(row["order_id"]),
        row["Customer_Name"],
        row["City"],
        row["Product"],
        row["Category"],
        to_int_or_none(row["Quantity"]),
        to_int_or_none(row["Unit_Price"]),
        to_int_or_none(row["Cost_Price"]),
        to_int_or_none(row["Revenue"]),
        to_int_or_none(row["Profit"]),
    )
    for _, row in df.iterrows()
]

cursor.executemany(query, rows_to_insert)
connection.commit()

print(f"✅ Attempted to insert {len(rows_to_insert)} row(s).")

# ==========================
# Verify Actual Rows in Table
# ==========================
cursor.execute("SELECT COUNT(*) FROM sales")
db_count = cursor.fetchone()[0]
print(f"✅ Total rows now in retail_analytics.sales: {db_count}")

# ==========================
# Close Connection
# ==========================
cursor.close()
connection.close()

print("✅ Connection Closed")
# import mysql.connector

# connection = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="root123",
#     database="retail_analytics",
# )
# cursor = connection.cursor()

# query = """
# INSERT INTO sales
# (order_id, Customer_Name, City, Product, Category,
#  Quantity, Unit_Price, Cost_Price, Revenue, Profit)
# VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
# """

# new_row = (1001, "Aarav Sharma", "Agra", "Wireless Mouse", "Electronics", 2, 600, 400, 1200, 400)

# cursor.execute(query, new_row)
# connection.commit()  # Required to save changes in the database

# print(f"✅ Inserted {cursor.rowcount} row. New ID: {cursor.lastrowid}")

# cursor.close()
# connection.close()