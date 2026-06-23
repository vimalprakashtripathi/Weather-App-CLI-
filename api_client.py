"""
api_client.py
--------------
Handles all communication with the Open-Meteo APIs:
  1. Geocoding API  -> converts a city name typed by the user into
                        latitude/longitude coordinates.
  2. Forecast API   -> fetches the current weather for those coordinates.

Open-Meteo is a free, open-source weather API that does NOT require
an API key, which is why it was chosen for this project.
Docs: https://open-meteo.com/en/docs
"""

import requests

# Base URLs for the two Open-Meteo endpoints we need
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

# How long (in seconds) we wait before giving up on a network request
REQUEST_TIMEOUT = 10


class WeatherAPIError(Exception):
    """Custom exception raised when something goes wrong talking to the API."""
    pass


def get_coordinates(city_name: str) -> dict:
    """
    Look up a city name and return its location details.

    Args:
        city_name: The name of the city typed by the user (e.g. "Tezpur").

    Returns:
        A dictionary with keys: name, country, latitude, longitude, admin1.

    Raises:
        WeatherAPIError: If the city cannot be found or the request fails.
    """
    params = {
        "name": city_name,
        "count": 1,        # we only need the single best match
        "language": "en",
        "format": "json",
    }

    try:
        response = requests.get(GEOCODING_URL, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        raise WeatherAPIError(f"Could not reach the geocoding service: {error}")

    data = response.json()
    results = data.get("results")

    if not results:
        raise WeatherAPIError(f'No city found matching "{city_name}". Please check the spelling.')

    top_match = results[0]
    return {
        "name": top_match.get("name"),
        "country": top_match.get("country", ""),
        "admin1": top_match.get("admin1", ""),   # state / region, e.g. "Assam"
        "latitude": top_match.get("latitude"),
        "longitude": top_match.get("longitude"),
        "timezone": top_match.get("timezone", "auto"),
    }


def get_current_weather(latitude: float, longitude: float, timezone: str = "auto") -> dict:
    """
    Fetch current weather conditions for a given coordinate pair.

    Args:
        latitude: Latitude of the location.
        longitude: Longitude of the location.
        timezone: IANA timezone string, or "auto" to let the API decide.

    Returns:
        A dictionary containing the "current" weather block from the API.

    Raises:
        WeatherAPIError: If the request fails or no data is returned.
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "timezone": timezone,
        "current": ",".join([
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "weather_code",
            "wind_speed_10m",
            "wind_direction_10m",
            "surface_pressure",
        ]),
        # Ask the API for °C and km/h explicitly (these are the defaults,
        # but being explicit keeps the code readable and future-proof).
        "temperature_unit": "celsius",
        "wind_speed_unit": "kmh",
    }

    try:
        response = requests.get(FORECAST_URL, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        raise WeatherAPIError(f"Could not reach the weather service: {error}")

    data = response.json()
    current = data.get("current")

    if not current:
        raise WeatherAPIError("Weather service returned no current-weather data.")

    return current
