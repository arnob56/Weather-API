import requests

def get_weather(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "Asia/Dhaka"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        current = response.json()["current"]
        print(f"Temperature: {current['temperature_2m']}°C")
        print(f"Humidity: {current['relative_humidity_2m']}%")
        print(f"Wind speed: {current['wind_speed_10m']} km/h")
    except requests.exceptions.RequestException as e:
        print("API error:", e)

# Dhaka
get_weather(23.8103, 90.4125)
