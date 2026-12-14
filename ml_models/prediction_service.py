
import joblib
import pandas as pd

from pathlib import Path

# Locate the saved ML model
BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = (
    BASE_DIR / "saved_models" / "crop_recommendation_model.pkl"
)

# Load the model once when this module is imported
model = joblib.load(MODEL_PATH)


def predict_crop(
    nitrogen,
    phosphorus,
    potassium,
    temperature,
    humidity,
    ph,
    rainfall
):
    """
    Predict a crop using soil and weather inputs.
    """

    input_data = pd.DataFrame([{
        "N": float(nitrogen),
        "P": float(phosphorus),
        "K": float(potassium),
        "temperature": float(temperature),
        "humidity": float(humidity),
        "ph": float(ph),
        "rainfall": float(rainfall)
    }])

    prediction = model.predict(input_data)

    return str(prediction[0])
