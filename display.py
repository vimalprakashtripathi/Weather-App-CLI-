"""
display.py
----------
Responsible for all terminal output formatting: banners, the weather
report card, and error messages. Keeping display logic separate from
the API and main logic makes the project easier to read and maintain.
"""

from weather_codes import describe_weather_code

# Width of the printed report box, in characters
BOX_WIDTH = 46


def print_banner() -> None:
    """Print the application's startup banner."""
    print("=" * BOX_WIDTH)
    print("WEATHER APP (CLI)".center(BOX_WIDTH))
    print("Powered by Open-Meteo  |  No API key needed".center(BOX_WIDTH))
    print("=" * BOX_WIDTH)


def print_menu() -> None:
    """Print the main menu options."""
    print("\nMENU")
    print("  1. Check current weather for a city")
    print("  2. Exit")


def _wind_direction_to_compass(degrees: float) -> str:
    """
    Convert a wind direction in degrees into a 16-point compass label.

    Args:
        degrees: Wind direction in degrees (0-360).

    Returns:
        A compass direction string, e.g. "NE".
    """
    directions = [
        "N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
        "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW",
    ]
    index = round(degrees / 22.5) % 16
    return directions[index]


def print_weather_report(location: dict, weather: dict) -> None:
    """
    Print a neatly formatted current-weather report to the terminal.

    Args:
        location: Dictionary returned by api_client.get_coordinates().
        weather: Dictionary returned by api_client.get_current_weather().
    """
    description, icon = describe_weather_code(weather.get("weather_code", -1))

    place_parts = [location["name"]]
    if location.get("admin1"):
        place_parts.append(location["admin1"])
    if location.get("country"):
        place_parts.append(location["country"])
    place_label = ", ".join(place_parts)

    temperature = weather.get("temperature_2m")
    feels_like = weather.get("apparent_temperature")
    humidity = weather.get("relative_humidity_2m")
    wind_speed = weather.get("wind_speed_10m")
    wind_dir_deg = weather.get("wind_direction_10m")
    pressure = weather.get("surface_pressure")

    print("\n" + "-" * BOX_WIDTH)
    print(f" {icon}  Weather in {place_label}".ljust(BOX_WIDTH))
    print("-" * BOX_WIDTH)
    print(f" Condition     : {description}")
    print(f" Temperature   : {temperature} °C")
    print(f" Feels like    : {feels_like} °C")
    print(f" Humidity      : {humidity}%")

    if wind_dir_deg is not None:
        compass = _wind_direction_to_compass(wind_dir_deg)
        print(f" Wind          : {wind_speed} km/h {compass}")
    else:
        print(f" Wind          : {wind_speed} km/h")

    print(f" Pressure      : {pressure} hPa")
    print(f" Observed at   : {weather.get('time', 'N/A')}")
    print("-" * BOX_WIDTH)


def print_error(message: str) -> None:
    """Print an error message in a consistent format."""
    print(f"\n[ERROR] {message}")


def print_goodbye() -> None:
    """Print a friendly exit message."""
    print("\nThank you for using Weather App (CLI). Goodbye! 👋")
