
import requests


def get_weather_by_city(city):

    # Step 1: Find the location coordinates
    geocoding_url = (
        "https://geocoding-api.open-meteo.com/v1/search"
    )

    geocoding_params = {
        "name": city,
        "count": 5,
        "language": "en",
        "format": "json",
    }

    location_response = requests.get(
        geocoding_url,
        params=geocoding_params,
        timeout=15
    )

    location_response.raise_for_status()

    location_data = location_response.json()

    results = location_data.get("results", [])

    if not results:
        raise ValueError("Location not found.")

    # Step 2: Select the first matching location
    location = results[0]

    latitude = location["latitude"]
    longitude = location["longitude"]

    # Step 3: Request weather information
    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m"
        ),
        "daily": "precipitation_sum",
        "timezone": "auto",
        "forecast_days": 1,
    }

    weather_response = requests.get(
        weather_url,
        params=weather_params,
        timeout=15
    )

    weather_response.raise_for_status()

    weather_data = weather_response.json()

    current = weather_data["current"]
    daily = weather_data["daily"]

    # Step 4: Prepare a clean result
    return {
        "city": location["name"],
        "district": location.get("admin2", ""),
        "state": location.get("admin1", ""),
        "country": location.get("country", ""),
        "latitude": latitude,
        "longitude": longitude,

        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],

        "rainfall_today": daily["precipitation_sum"][0],

        "weather_time": current["time"],
    }
