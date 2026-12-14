
def analyze_weather(weather):

    alerts = []

    temperature = float(weather.temperature)
    rainfall = float(weather.rainfall_today)

    # --------------------------------
    # 1. HEAVY RAINFALL
    # --------------------------------

    if rainfall >= 50:

        alerts.append({
            "alert_type": "heavy_rain",
            "severity": "high",
            "message": (
                f"Heavy rainfall recorded in {weather.city}. "
                f"Recorded rainfall is {rainfall} mm. "
                "Monitor local weather updates and check "
                "for possible waterlogging in fields."
            )
        })

    # --------------------------------
    # 2. HIGH TEMPERATURE
    # --------------------------------

    if temperature >= 38:

        alerts.append({
            "alert_type": "high_temperature",
            "severity": "high",
            "message": (
                f"High temperature recorded in {weather.city}. "
                f"Current recorded temperature is {temperature}°C. "
                "Monitor crop conditions and local heat advisories."
            )
        })

    # --------------------------------
    # 3. LOW RAINFALL OBSERVATION
    # --------------------------------

    if rainfall <= 1:

        alerts.append({
            "alert_type": "low_rainfall",
            "severity": "info",
            "message": (
                f"Very little rainfall was recorded in {weather.city} "
                "for the selected weather period. "
                "Check actual field soil moisture before making "
                "irrigation decisions."
            )
        })

    # --------------------------------
    # 4. HOT AND DRY WEATHER
    # --------------------------------

    if temperature >= 35 and rainfall <= 1:

        alerts.append({
            "alert_type": "hot_dry",
            "severity": "warning",
            "message": (
                f"Hot and dry weather conditions were recorded "
                f"in {weather.city}. Temperature: {temperature}°C. "
                "Monitor crop stress and check soil moisture."
            )
        })

    return alerts
