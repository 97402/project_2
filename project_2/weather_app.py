import requests

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Depositing rime fog",
    51: "Light drizzle", 53: "Moderate drizzle", 55: "Dense drizzle",
    61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
    71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
    80: "Rain showers", 81: "Moderate rain showers", 82: "Violent rain showers",
    95: "Thunderstorm", 96: "Thunderstorm with hail",
}


def get_coordinates(city_name):
    """Uses the Open-Meteo Geocoding API to convert a city name into lat/lon."""
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city_name, "count": 1}

    response = requests.get(url, params=params)
    data = response.json()

    if "results" not in data or len(data["results"]) == 0:
        return None

    result = data["results"][0]
    return {
        "name": result["name"],
        "country": result.get("country", ""),
        "latitude": result["latitude"],
        "longitude": result["longitude"]
    }


def get_weather(latitude, longitude):
    """Fetches current weather data for the given coordinates."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True
    }

    response = requests.get(url, params=params)
    data = response.json()
    return data.get("current_weather", {})


def display_weather(city_name):
    """Searches for a city and displays its current weather."""
    print(f"\nSearching for '{city_name}'...")
    location = get_coordinates(city_name)

    if location is None:
        print(f"City '{city_name}' not found. Please check the spelling and try again.")
        return

    weather = get_weather(location["latitude"], location["longitude"])

    if not weather:
        print("Could not retrieve weather data. Please try again later.")
        return

    condition = WEATHER_CODES.get(weather.get("weathercode"), "Unknown")

    print("-" * 40)
    print(f"Weather in {location['name']}, {location['country']}")
    print("-" * 40)
    print(f"Temperature   : {weather.get('temperature')}°C")
    print(f"Wind Speed    : {weather.get('windspeed')} km/h")
    print(f"Condition     : {condition}")
    print(f"Time          : {weather.get('time')}")
    print("-" * 40)


def main():
    print("=== Weather Search App ===")
    print("Type a city name to check its current weather.")
    print("Type 'exit' to quit.\n")

    while True:
        city = input("Enter city name: ").strip()

        if city.lower() == "exit":
            print("Goodbye!")
            break

        if city == "":
            print("Please enter a valid city name.")
            continue

        display_weather(city)
        print()


if __name__ == "__main__":
    main()
