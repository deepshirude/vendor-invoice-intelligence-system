import joblib

from risk_data_loader import load_risk_dataset

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
)

# ---------------------------------
# Load Dataset
# ---------------------------------

df = load_risk_dataset()

# ---------------------------------
# Features
# ---------------------------------

X = df[
    [
        "PurchaseCost",
        "InvoiceCost",
        "Freight",
        "ReceivingDelay",
    ]
]

y = df["risk_flag"]

# ---------------------------------
# Train/Test Split
# ---------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
)

# ---------------------------------
# Scaling
# ---------------------------------

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# ---------------------------------
# Parameter Grid
# ---------------------------------

param_grid = {
    "n_estimators": [100, 200],
    "max_depth": [None, 10, 20],
    "min_samples_split": [2, 5],
    "min_samples_leaf": [1, 2],
}

# ---------------------------------
# Grid Search
# ---------------------------------

grid_search = GridSearchCV(
    estimator=RandomForestClassifier(random_state=42),
    param_grid=param_grid,
    scoring="f1",
    cv=5,
    n_jobs=-1,
)

print("Running GridSearchCV...\n")

grid_search.fit(X_train, y_train)

best_model = grid_search.best_estimator_

# ---------------------------------
# Evaluation
# ---------------------------------

pred = best_model.predict(X_test)

print("=" * 60)
print("Best Parameters")
print("=" * 60)
print(grid_search.best_params_)

print("\n")

print("=" * 60)
print("Evaluation")
print("=" * 60)

print(f"Accuracy : {accuracy_score(y_test, pred):.4f}")
print(f"Precision: {precision_score(y_test, pred):.4f}")
print(f"Recall   : {recall_score(y_test, pred):.4f}")
print(f"F1 Score : {f1_score(y_test, pred):.4f}")

# ---------------------------------
# Save Model
# ---------------------------------

joblib.dump(best_model, "models/risk_model_tuned.pkl")
joblib.dump(scaler, "models/scaler.pkl")

print("\nTuned model saved successfully!")