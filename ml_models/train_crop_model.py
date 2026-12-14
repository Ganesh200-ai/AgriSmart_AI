
import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Set project paths
BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR / "datasets" / "crop_recommendation.csv"
MODEL_DIR = BASE_DIR / "saved_models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

# 2. Load dataset
df = pd.read_csv(DATASET_PATH)

# 3. Select input features
X = df[
    [
        "N",
        "P",
        "K",
        "temperature",
        "humidity",
        "ph",
        "rainfall",
    ]
]

# 4. Select output label
y = df["label"]

# 5. Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# 6. Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# 7. Train the model
model.fit(X_train, y_train)

# 8. Test the model
predictions = model.predict(X_test)

# 9. Evaluate performance
accuracy = accuracy_score(y_test, predictions)

print("\nMODEL TRAINING COMPLETED")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, predictions))

# 10. Save the trained model
model_path = MODEL_DIR / "crop_recommendation_model.pkl"

joblib.dump(model, model_path)

print("\nMODEL SAVED SUCCESSFULLY")
print("Saved at:", model_path)
