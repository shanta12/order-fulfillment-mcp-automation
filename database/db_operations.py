import sqlite3
import pandas as pd
from config.settings import DATABASE_NAME


# 🔹 Create DB Connection
def get_connection():
    return sqlite3.connect(DATABASE_NAME)


# 🔹 Initialize Database (CREATE TABLE)
def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            email TEXT,
            product TEXT,
            address TEXT,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()

def get_new_orders():
    initialize_database()
    seed_sample_orders()  # 👈 Add this line

    conn = get_connection()
    query = "SELECT * FROM orders WHERE status = ?"
    orders = pd.read_sql_query(query, conn, params=("NEW",))
    conn.close()
    return orders


# 🔹 Update Order Status
def update_order_status(order_id, status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE orders SET status = ? WHERE id = ?",
        (status, order_id)
    )

    conn.commit()
    conn.close()


# 🔹 Insert New Order
def insert_order(customer_name, email, product, address):
    initialize_database()  # Ensure table exists

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO orders (customer_name, email, product, address, status)
        VALUES (?, ?, ?, ?, ?)
    """, (customer_name, email, product, address, "NEW"))

    conn.commit()
    conn.close()


# 🔹 Get All Orders
def get_all_orders():
    initialize_database()

    conn = get_connection()
    query = "SELECT * FROM orders"
    orders = pd.read_sql_query(query, conn)
    conn.close()
    return orders

def seed_sample_orders():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM orders")
    count = cursor.fetchone()[0]

    # If table empty → insert sample orders
    if count == 0:
        sample_data = [
            ("Rahul Sharma", "rahul@example.com", "Laptop", "Pune, India", "NEW"),
            ("Priya Mehta", "priya@example.com", "Mobile", "Mumbai, India", "NEW"),
            ("Amit Verma", "amit@example.com", "Headphones", "Delhi, India", "NEW")
        ]

        cursor.executemany("""
            INSERT INTO orders (customer_name, email, product, address, status)
            VALUES (?, ?, ?, ?, ?)
        """, sample_data)

        conn.commit()

    conn.close()