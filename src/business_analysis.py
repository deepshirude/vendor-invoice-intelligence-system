import pandas as pd
from data_loader import load_vendor_invoice

df = load_vendor_invoice()

vendor_spend = (
    df.groupby("VendorName")["Dollars"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Vendors by Total Spend\n")
print(vendor_spend.head(10))

print("\n")

vendor_freight = (
    df.groupby("VendorName")["Freight"]
    .sum()
    .sort_values(ascending=False)
)

print("Top 10 Vendors by Freight Cost\n")
print(vendor_freight.head(10))


print("\n")

avg_order = (
    df.groupby("VendorName")["Dollars"]
    .mean()
    .sort_values(ascending=False)
)

print("Highest Average Invoice Value\n")
print(avg_order.head(10))

df["FreightPercentage"] = (
    df["Freight"] / df["Dollars"]
) * 100

freight_pct = (
    df.groupby("VendorName")["FreightPercentage"]
    .mean()
    .sort_values(ascending=False)
)

print("\nHighest Freight Percentage Vendors\n")
print(freight_pct.head(10))

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

monthly = (
    df.groupby(df["InvoiceDate"].dt.month)["Dollars"]
    .sum()
)

print(monthly)