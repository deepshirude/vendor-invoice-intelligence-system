import sqlite3
import pandas as pd

DATABASE_PATH = "data/inventory.db"


def load_vendor_invoice():
    """
    Load the vendor_invoice table from SQLite database.
    """

    conn = sqlite3.connect(DATABASE_PATH)

    query = """
    SELECT *
    FROM vendor_invoice
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df