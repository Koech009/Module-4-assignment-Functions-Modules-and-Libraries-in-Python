import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=-1.29&longitude=36.82&current_weather=true"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    data = response.json()
    temperature = data["current_weather"]["temperature"]
    wind_speed = data["current_weather"]["windspeed"]

    print("Current Temperature (°C):", temperature)
    print("Wind Speed (km/h):", wind_speed)

except requests.exceptions.RequestException as error:
    print("Unable to fetch data")
    print("Reason:", error)
