import pandas as pd


def create_features(df):
    """
    Create new features from raw invoice data.
    """

    df = df.copy()

    # Convert string columns into datetime
    df["PODate"] = pd.to_datetime(df["PODate"])
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["PayDate"] = pd.to_datetime(df["PayDate"])

    # Days taken to generate invoice
    df["DaysToInvoice"] = (
        df["InvoiceDate"] - df["PODate"]
    ).dt.days

    # Days taken to pay invoice
    df["DaysToPay"] = (
        df["PayDate"] - df["InvoiceDate"]
    ).dt.days

    return df