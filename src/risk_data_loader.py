import sqlite3
import pandas as pd

DATABASE_PATH = "data/inventory.db"


def load_risk_dataset():
    """
    Load and prepare dataset for invoice risk classification.
    """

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

    # ----------------------------
    # Feature Engineering
    # ----------------------------

    df["CostDifference"] = (
        df["InvoiceCost"] - df["PurchaseCost"]
    )

    df["PODate"] = pd.to_datetime(df["PODate"])
    df["ReceivingDate"] = pd.to_datetime(df["ReceivingDate"])

    df["ReceivingDelay"] = (
        df["ReceivingDate"] - df["PODate"]
    ).dt.days

    # ----------------------------
    # Target Variable
    # ----------------------------

    df["risk_flag"] = (
        (df["CostDifference"].abs() > 1)
        | (df["ReceivingDelay"] > 10)
    ).astype(int)

    return df