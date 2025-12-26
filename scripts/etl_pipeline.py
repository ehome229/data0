import pandas as pd
import mysql.connector

# -------------------
# DATABASE CONNECTION
# -------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="sales_db"
)
cursor = conn.cursor()

# -------------------
# LOAD DATA
# -------------------
customers = pd.read_csv("data/customers.csv")
products = pd.read_csv("data/products.csv")
stores = pd.read_csv("data/stores.csv")
sales = pd.read_csv("data/sales.csv")

# -------------------
# INSERT CUSTOMERS
# -------------------
for _, row in customers.iterrows():
    cursor.execute("""
        INSERT INTO customers
        (customer_name, gender, age, country, city, customer_segment, registration_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, tuple(row))

# -------------------
# INSERT PRODUCTS
# -------------------
for _, row in products.iterrows():
    cursor.execute("""
        INSERT INTO products
        (product_name, category, sub_category, brand, unit_cost)
        VALUES (%s, %s, %s, %s, %s)
    """, tuple(row))

# -------------------
# INSERT STORES
# -------------------
for _, row in stores.iterrows():
    cursor.execute("""
        INSERT INTO stores
        (store_name, country, city, store_type, opening_date)
        VALUES (%s, %s, %s, %s, %s)
    """, tuple(row))

# -------------------
# INSERT SALES FACT
# -------------------
for _, row in sales.iterrows():
    total_price = row["quantity"] * row["unit_price"]
    cursor.execute("""
        INSERT INTO sales_fact
        (date, customer_id, product_id, store_id, quantity, unit_price, total_price)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        row["date"],
        row["customer_id"],
        row["product_id"],
        row["store_id"],
        row["quantity"],
        row["unit_price"],
        total_price
    ))

conn.commit()
cursor.close()
conn.close()

print("✅ Pipeline ETL exécuté avec succès")
