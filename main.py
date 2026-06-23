"""
main.py
-------
Entry point for the Weather App (CLI).

This program lets a user type the name of any city and instantly see
its current weather conditions, fetched live from the free Open-Meteo
API (https://open-meteo.com), which requires no API key.

Run it with:
    python main.py

Project structure:
    main.py          -> menu loop / program flow (this file)
    api_client.py     -> all network calls to Open-Meteo
    weather_codes.py  -> maps numeric weather codes to readable text
    display.py        -> all terminal output / formatting
"""

from api_client import get_coordinates, get_current_weather, WeatherAPIError
from display import (
    print_banner,
    print_menu,
    print_weather_report,
    print_error,
    print_goodbye,
)


def check_weather_flow() -> None:
    """
    Handle the full "check weather for a city" user flow:
    ask for a city name, geocode it, fetch the weather, and display it.
    Any failure along the way is caught and shown as a friendly error.
    """
    city_name = input("\nEnter city name: ").strip()

    if not city_name:
        print_error("City name cannot be empty.")
        return

    try:
        location = get_coordinates(city_name)
        weather = get_current_weather(
            latitude=location["latitude"],
            longitude=location["longitude"],
            timezone=location["timezone"],
        )
        print_weather_report(location, weather)

    except WeatherAPIError as error:
        # Errors we raised ourselves (bad city name, network issue, etc.)
        print_error(str(error))
    except Exception as error:  # noqa: BLE001 - last-resort safety net for CLI use
        # Catches anything unexpected so the whole program doesn't crash.
        print_error(f"An unexpected error occurred: {error}")


def main() -> None:
    """Run the main menu loop until the user chooses to exit."""
    print_banner()

    while True:
        print_menu()
        choice = input("Choose an option (1-2): ").strip()

        if choice == "1":
            check_weather_flow()
        elif choice == "2":
            print_goodbye()
            break
        else:
            print_error("Invalid option. Please enter 1 or 2.")


if __name__ == "__main__":
    main()
