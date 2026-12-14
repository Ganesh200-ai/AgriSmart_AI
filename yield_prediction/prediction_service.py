import joblib
import pandas as pd

from pathlib import Path


MODEL_PATH = (
    Path(__file__).resolve().parent
    / "ml_models"
    / "yield_model.joblib"
)


def predict_yield(
    crop_type,
    season,
    nitrogen,
    phosphorus,
    potassium,
    rainfall_mm,
    temperature_c
):

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Yield model not found. Train the model first."
        )

    model = joblib.load(MODEL_PATH)

    input_data = pd.DataFrame([{
        "crop_type": crop_type,
        "season": season,
        "nitrogen": nitrogen,
        "phosphorus": phosphorus,
        "potassium": potassium,
        "rainfall_mm": rainfall_mm,
        "temperature_c": temperature_c,
    }])

    prediction = model.predict(input_data)[0]

    return max(float(prediction), 0)