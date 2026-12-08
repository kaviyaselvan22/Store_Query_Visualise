
from db_tools import get_conn

conn = get_conn()

print("SQLite database connection successful!")

conn.close()
