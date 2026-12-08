
import sqlite3
import pandas as pd

DB_FILE = "prices.db"


# Connect to SQLite database
def get_conn():

    conn = sqlite3.connect(DB_FILE)

    conn.execute("PRAGMA foreign_keys = ON")

    return conn


# Execute SQL query and return DataFrame
def q(sql, params=None):

    with get_conn() as conn:

        return pd.read_sql_query(
            sql,
            conn,
            params=params
        )

