
from ml_models.prediction_service import predict_crop


def get_crop_prediction(soil_test, weather_data):

    result = predict_crop(
        nitrogen=float(soil_test.nitrogen),
        phosphorus=float(soil_test.phosphorus),
        potassium=float(soil_test.potassium),
        temperature=float(weather_data["temperature"]),
        humidity=float(weather_data["humidity"]),
        ph=float(soil_test.ph_value),
        rainfall=float(weather_data["rainfall"])
    )

    return result
