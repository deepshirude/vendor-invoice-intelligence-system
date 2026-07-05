import joblib
import pandas as pd

# Load scaler and model
scaler = joblib.load("models/scaler.pkl")
model = joblib.load("models/risk_model.pkl")


def predict_risk(
    purchase_cost,
    invoice_cost,
    freight,
    receiving_delay,
):
    """
    Predict invoice risk.
    """

    input_df = pd.DataFrame(
        {
            "PurchaseCost": [purchase_cost],
            "InvoiceCost": [invoice_cost],
            "Freight": [freight],
            "ReceivingDelay": [receiving_delay],
        }
    )

    input_scaled = scaler.transform(input_df)

    prediction = model.predict(input_scaled)

    return "High Risk" if prediction[0] == 1 else "Normal"


if __name__ == "__main__":

    result = predict_risk(
        purchase_cost=10000,
        invoice_cost=10000,
        freight=350,
        receiving_delay=8,
    )

    print(result)