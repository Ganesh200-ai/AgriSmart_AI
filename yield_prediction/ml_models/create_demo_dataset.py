import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)

crops = ["Soybean", "Wheat", "Rice", "Maize", "Cotton"]
seasons = ["Kharif", "Rabi", "Zaid"]

rows = []

# Artificial values used only for software demonstration.
demo_base = {
    "Soybean": 2.0,
    "Wheat": 3.0,
    "Rice": 3.5,
    "Maize": 4.0,
    "Cotton": 2.2,
}

for i in range(600):

    crop = np.random.choice(crops)
    season = np.random.choice(seasons)

    nitrogen = np.random.uniform(20, 150)
    phosphorus = np.random.uniform(10, 100)
    potassium = np.random.uniform(10, 150)

    rainfall = np.random.uniform(200, 1200)
    temperature = np.random.uniform(15, 38)

    # Artificial relationship for demonstrating regression.
    yield_value = (
        demo_base[crop]
        + (nitrogen * 0.002)
        + (phosphorus * 0.001)
        + (potassium * 0.0005)
        + (rainfall * 0.0003)
        - (abs(temperature - 27) * 0.025)
        + np.random.normal(0, 0.15)
    )

    rows.append({
        "crop_type": crop,
        "season": season,
        "nitrogen": round(nitrogen, 2),
        "phosphorus": round(phosphorus, 2),
        "potassium": round(potassium, 2),
        "rainfall_mm": round(rainfall, 2),
        "temperature_c": round(temperature, 2),
        "yield_tons_per_hectare": round(max(yield_value, 0.1), 2),
    })

df = pd.DataFrame(rows)

output_path = Path(__file__).resolve().parent / "demo_yield_data.csv"

df.to_csv(output_path, index=False)

print("Demo dataset created successfully!")
print(df.head())
print("Total records:", len(df))
print("Saved at:", output_path)