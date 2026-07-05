import joblib
import pandas as pd

# Load trained model
model = joblib.load("models/freight_model.pkl")


def predict_freight(quantity, dollars, days_to_invoice, days_to_pay):
    """
    Predict freight cost.
    """

    input_df = pd.DataFrame(
        {
            "Quantity": [quantity],
            "Dollars": [dollars],
            "DaysToInvoice": [days_to_invoice],
            "DaysToPay": [days_to_pay],
        }
    )

    prediction = model.predict(input_df)

    return round(float(prediction[0]), 2)


if __name__ == "__main__":

    result = predict_freight(
        quantity=100,
        dollars=5000,
        days_to_invoice=5,
        days_to_pay=30,
    )

    print(f"Predicted Freight: {result}")