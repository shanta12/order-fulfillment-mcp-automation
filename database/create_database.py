import sqlite3
from config.settings import DATABASE_NAME

conn = sqlite3.connect(DATABASE_NAME)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    email TEXT,
    product TEXT,
    status TEXT
)
""")

# Insert sample order
cursor.execute("""
INSERT INTO orders (customer_name, email, product, status)
VALUES ('Shanta', 'test@example.com', 'Laptop', 'NEW')
""")

conn.commit()
conn.close()

print("Database created successfully.")