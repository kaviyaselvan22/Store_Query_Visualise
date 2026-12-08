
import sqlite3
import pandas as pd
import os

from db_tools import get_conn, DB_FILE

# Load datasets
products_df = pd.read_csv(
    "output/standardised_data.csv"
)

history_df = pd.read_csv(
    "output/simulated_price_history.csv"
)

# Remove old database if it already exists
if os.path.exists(DB_FILE):
    os.remove(DB_FILE)

# Create database connection
conn = get_conn()

cursor = conn.cursor()

# Create tables
cursor.executescript("""
CREATE TABLE sources (
    source_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    url TEXT
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    rating REAL,
    FOREIGN KEY (source_id) REFERENCES sources(source_id),
    UNIQUE(source_id, name)
);

CREATE TABLE price_history (
    price_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    price REAL NOT NULL,
    in_stock INTEGER,
    scraped_date TEXT NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
""")

# Insert source information
sources = products_df["source"].unique()

for source in sources:

    if source == "Computers":
        url = "https://webscraper.io/test-sites/e-commerce/static"
    else:
        # Laptops is a synthetic practice dataset
        url = None

    cursor.execute(
        """
        INSERT INTO sources (name, url)
        VALUES (?, ?)
        """,
        (source, url)
    )

# Get source IDs
cursor.execute("SELECT source_id, name FROM sources")

source_map = {
    name: source_id
    for source_id, name in cursor.fetchall()
}

# Insert products
product_map = {}

for _, row in products_df.iterrows():

    source_id = source_map[row["source"]]

    rating = (
        None if pd.isna(row["rating"])
        else float(row["rating"])
    )

    cursor.execute(
        """
        INSERT INTO products (source_id, name, rating)
        VALUES (?, ?, ?)
        """,
        (source_id, row["product_name"], rating)
    )

    product_map[
        (row["source"], row["product_name"])
    ] = cursor.lastrowid

# Insert price history
history_records = []

for _, row in history_df.iterrows():

    product_id = product_map[
        (row["source"], row["product_name"])
    ]

    in_stock = (
        None if pd.isna(row["in_stock"])
        else int(bool(row["in_stock"]))
    )

    history_records.append((
        product_id,
        float(row["price"]),
        in_stock,
        str(row["scraped_date"])
    ))

cursor.executemany(
    """
    INSERT INTO price_history
    (product_id, price, in_stock, scraped_date)
    VALUES (?, ?, ?, ?)
    """,
    history_records
)

# Save changes
conn.commit()

# Check table record counts
print("\n========== DATABASE CREATED ==========")

for table in ["sources", "products", "price_history"]:

    cursor.execute(
        f"SELECT COUNT(*) FROM {table}"
    )

    count = cursor.fetchone()[0]

    print(f"{table}: {count} records")

conn.close()

print("\nDatabase saved as:", DB_FILE)
print("Database creation completed successfully!")

