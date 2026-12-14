import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score


BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR / "demo_yield_data.csv"

MODEL_PATH = BASE_DIR / "yield_model.joblib"


# 1. Load dataset
df = pd.read_csv(DATASET_PATH)

print("Dataset loaded successfully")
print(df.head())


# 2. Separate features and target
X = df[
    [
        "crop_type",
        "season",
        "nitrogen",
        "phosphorus",
        "potassium",
        "rainfall_mm",
        "temperature_c",
    ]
]

y = df["yield_tons_per_hectare"]


# 3. Identify categorical and numerical columns
categorical_features = ["crop_type", "season"]

numerical_features = [
    "nitrogen",
    "phosphorus",
    "potassium",
    "rainfall_mm",
    "temperature_c",
]


# 4. Convert text categories into numerical features
preprocessor = ColumnTransformer(
    transformers=[
        (
            "categories",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)


# 5. Create ML pipeline
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),

        (
            "regressor",
            RandomForestRegressor(
                n_estimators=200,
                random_state=42
            )
        )
    ]
)


# 6. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)


# 7. Train model
model.fit(X_train, y_train)

print("Model training completed!")


# 8. Test model
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)

r2 = r2_score(y_test, predictions)

print("Mean Absolute Error:", mae)

print("R2 Score:", r2)


# 9. Save model
joblib.dump(model, MODEL_PATH)

print("Model saved successfully!")
print("Model location:", MODEL_PATH)