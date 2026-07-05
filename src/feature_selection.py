from scipy.stats import ttest_ind
from risk_data_loader import load_risk_dataset

df = load_risk_dataset()

# -------------------------
# Features to Test
# -------------------------

features = [
    "PurchaseCost",
    "InvoiceCost",
    "Quantity",
    "Freight",
    "ReceivingDelay",
]

print("=" * 60)
print("T-Test Results")
print("=" * 60)

for feature in features:

    normal = df[df["risk_flag"] == 0][feature]

    risky = df[df["risk_flag"] == 1][feature]

    statistic, pvalue = ttest_ind(
        normal,
        risky,
        equal_var=False,
    )

    print(f"\n{feature}")
    print(f"T Statistic : {statistic:.3f}")
    print(f"P Value     : {pvalue:.6f}")