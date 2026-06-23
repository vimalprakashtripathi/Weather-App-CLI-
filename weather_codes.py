"""
weather_codes.py
-----------------
Maps Open-Meteo's numeric WMO weather codes to human-readable
descriptions and a matching emoji icon.

Reference: https://open-meteo.com/en/docs (WMO Weather interpretation codes)
"""

# WMO Weather interpretation codes (used by Open-Meteo's "weather_code" field)
WEATHER_CODES = {
    0: ("Clear sky", "☀️"),
    1: ("Mainly clear", "🌤️"),
    2: ("Partly cloudy", "⛅"),
    3: ("Overcast", "☁️"),
    45: ("Fog", "🌫️"),
    48: ("Depositing rime fog", "🌫️"),
    51: ("Light drizzle", "🌦️"),
    53: ("Moderate drizzle", "🌦️"),
    55: ("Dense drizzle", "🌧️"),
    56: ("Light freezing drizzle", "🌧️"),
    57: ("Dense freezing drizzle", "🌧️"),
    61: ("Slight rain", "🌧️"),
    63: ("Moderate rain", "🌧️"),
    65: ("Heavy rain", "🌧️"),
    66: ("Light freezing rain", "🌧️"),
    67: ("Heavy freezing rain", "🌧️"),
    71: ("Slight snow fall", "🌨️"),
    73: ("Moderate snow fall", "🌨️"),
    75: ("Heavy snow fall", "❄️"),
    77: ("Snow grains", "❄️"),
    80: ("Slight rain showers", "🌦️"),
    81: ("Moderate rain showers", "🌧️"),
    82: ("Violent rain showers", "⛈️"),
    85: ("Slight snow showers", "🌨️"),
    86: ("Heavy snow showers", "❄️"),
    95: ("Thunderstorm", "⛈️"),
    96: ("Thunderstorm with slight hail", "⛈️"),
    99: ("Thunderstorm with heavy hail", "⛈️"),
}


def describe_weather_code(code: int) -> tuple[str, str]:
    """
    Convert a numeric WMO weather code into a (description, icon) tuple.

    Args:
        code: The integer weather code returned by the Open-Meteo API.

    Returns:
        A tuple of (description, emoji_icon). Falls back to a generic
        "Unknown" description if the code is not recognised.
    """
    return WEATHER_CODES.get(code, ("Unknown conditions", "❓"))
