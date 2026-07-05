import sqlite3
import pandas as pd

DATABASE_PATH = "data/inventory.db"

conn = sqlite3.connect(DATABASE_PATH)

df = pd.read_sql_query(
    """
    SELECT *
    FROM vendor_invoice
    """,
    conn
)

conn.close()

print("=" * 60)
print("FIRST 5 ROWS")
print("=" * 60)
print(df.head())

print("\n")

print("=" * 60)
print("SHAPE")
print("=" * 60)
print(df.shape)

print("\n")

print("=" * 60)
print("DATA TYPES")
print("=" * 60)
print(df.dtypes)

print("\n")

print("=" * 60)
print("MISSING VALUES")
print("=" * 60)
print(df.isnull().sum())

print("\n")

print("=" * 60)
print("DUPLICATES")
print("=" * 60)
print(df.duplicated().sum())

print("\n")

print("=" * 60)
print("STATISTICS")
print("=" * 60)
print(df.describe())

print("\n")
print("=" * 60)
print("CORRELATION")
print("=" * 60)

numeric_df = df.select_dtypes(include="number")

print(numeric_df.corr())