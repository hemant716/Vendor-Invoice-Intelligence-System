import joblib
import pandas as pd

MODEL_PATH = "W:\Eng project\Data science\Invoice-intelligence\models\predict_freight_model.pkl"


def load_model(model_path: str = MODEL_PATH):
    """
    Load trained freight cost prediction model.
    """
    with open(model_path, "rb") as f:
        model = joblib.load(f)

    return model


def predict_freight_cost(input_data):
    """
    Predict freight cost for new vendor invoices.

    Parameters
    ----------
    input_data : dict
        Example:
        {"Dollars": [18500, 9000]}

    Returns
    -------
    pd.DataFrame
        Input data with predicted freight cost column.
    """

    model = load_model()

    # Convert dictionary to DataFrame safely
    input_df = pd.DataFrame(input_data)

    # Generate predictions
    predictions = model.predict(input_df)

    # Add prediction column
    input_df["predicted_freight"] = predictions.round(2)

    return input_df


if __name__ == "__main__":

    # Example inference run
    sample_data = {
        "Dollars": [18500, 9000, 3000, 2000]
    }

    prediction = predict_freight_cost(sample_data)

    print(prediction)

    