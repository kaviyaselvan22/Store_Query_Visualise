
from db_tools import get_conn

conn = get_conn()
cursor = conn.cursor()

print("\n========== C8: DATABASE VERIFICATION ==========")

# Check database tables
cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
""")

tables = cursor.fetchall()

print("\nDatabase tables:")

for table in tables:
    print("-", table[0])


# Check record counts
print("\nRecord counts:")

for table in ["sources", "products", "price_history"]:

    cursor.execute(
        f"SELECT COUNT(*) FROM {table}"
    )

    count = cursor.fetchone()[0]

    print(f"{table}: {count}")


# Check foreign key relationships
cursor.execute("PRAGMA foreign_key_check")

errors = cursor.fetchall()

print("\nForeign key check:")

if errors:
    print("Errors found:", errors)
else:
    print("No foreign key errors found!")


conn.close()

print("\nDatabase verification completed!")
