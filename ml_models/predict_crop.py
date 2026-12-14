
import joblib
import pandas as pd

from pathlib import Path

# 1. Find the saved model
BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "saved_models" / "crop_recommendation_model.pkl"

# 2. Load the trained model
model = joblib.load(MODEL_PATH)

print("AgriSmart AI Crop Prediction System")
print("-----------------------------------")

# 3. Take agricultural input values
nitrogen = float(input("Enter Nitrogen value: "))
phosphorus = float(input("Enter Phosphorus value: "))
potassium = float(input("Enter Potassium value: "))

temperature = float(input("Enter Temperature in Celsius: "))
humidity = float(input("Enter Humidity percentage: "))
ph = float(input("Enter soil pH: "))
rainfall = float(input("Enter Rainfall in mm: "))

# 4. Prepare input in the same feature order
input_data = pd.DataFrame([{
    "N": nitrogen,
    "P": phosphorus,
    "K": potassium,
    "temperature": temperature,
    "humidity": humidity,
    "ph": ph,
    "rainfall": rainfall
}])

# 5. Predict crop
prediction = model.predict(input_data)

# 6. Display result
print("\nCrop Prediction Result")
print("----------------------")
print("Predicted Crop:", prediction[0])
