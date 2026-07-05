import sqlite3
import pandas as pd

DATABASE_PATH = "data/inventory.db"

conn = sqlite3.connect(DATABASE_PATH)

query = """
SELECT
    p.PONumber,

    SUM(p.Dollars) AS PurchaseCost,

    v.Dollars AS InvoiceCost,

    p.PODate,

    p.ReceivingDate,

    v.InvoiceDate,

    v.PayDate,

    v.Quantity,

    v.Freight,

    v.VendorNumber,

    v.VendorName

FROM purchases p

LEFT JOIN vendor_invoice v
ON p.PONumber = v.PONumber

GROUP BY p.PONumber
"""

df = pd.read_sql_query(query, conn)

conn.close()

print(df.head())

print("\nShape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())


# -------------------------------------------------
# Cost Difference
# -------------------------------------------------

df["CostDifference"] = df["InvoiceCost"] - df["PurchaseCost"]

print("=" * 60)
print("Cost Difference Statistics")
print("=" * 60)

print(df["CostDifference"].describe())

print("\n")

print("Invoices with Cost Difference")

print((df["CostDifference"] != 0).sum())

df["PODate"] = pd.to_datetime(df["PODate"])
df["ReceivingDate"] = pd.to_datetime(df["ReceivingDate"])

df["ReceivingDelay"] = (
    df["ReceivingDate"] - df["PODate"]
).dt.days

print("\n")

print("=" * 60)
print("Receiving Delay Statistics")
print("=" * 60)

print(df["ReceivingDelay"].describe())

print("\nInvoices with Delay > 10 days")

print((df["ReceivingDelay"] > 10).sum())


# -------------------------------------------------
# Create Risk Label
# -------------------------------------------------

df["risk_flag"] = (
    (df["CostDifference"].abs() > 1)
    | (df["ReceivingDelay"] > 10)
).astype(int)

print("\n")
print("=" * 60)
print("Risk Label Distribution")
print("=" * 60)

print(df["risk_flag"].value_counts())

print("\n")

print(df["risk_flag"].value_counts(normalize=True) * 100)