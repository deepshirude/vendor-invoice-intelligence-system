from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)

from data_loader import load_vendor_invoice
from feature_engineering import create_features
from freight_model import train_freight_model
from utils import save_model


print("=" * 60)
print("Loading Data...")
print("=" * 60)

df = load_vendor_invoice()

print(df.shape)

print("=" * 60)
print("Feature Engineering...")
print("=" * 60)

df = create_features(df)

# Features
X = df[
    [
        "Quantity",
        "Dollars",
        "DaysToInvoice",
        "DaysToPay",
    ]
]

# Target
y = df["Freight"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
)

print("=" * 60)
print("Training Model...")
print("=" * 60)

model = train_freight_model(
    X_train,
    y_train,
)

predictions = model.predict(X_test)

print("=" * 60)
print("Evaluation")
print("=" * 60)

print(
    "MAE:",
    mean_absolute_error(y_test, predictions),
)

print(
    "MSE:",
    mean_squared_error(y_test, predictions),
)

print(
    "R2:",
    r2_score(y_test, predictions),
)

save_model(
    model,
    "models/freight_model.pkl",
)

print("\nModel Saved Successfully!")