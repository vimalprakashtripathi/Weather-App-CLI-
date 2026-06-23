# Weather App (CLI) — Technical Documentation

## 1. Overview

Weather App (CLI) is a terminal-based Python program that retrieves
and displays **live current weather data** for any city the user
types in. It was built as a 4-week internship project (Intern ID:
`CTTS088`) to demonstrate clean code organization, API integration,
and proper error handling in a real-world style mini-application.

## 2. Why Open-Meteo?

Most popular weather APIs (e.g. OpenWeatherMap) require account
registration and an API key, plus a waiting period for the key to
activate. **Open-Meteo** (https://open-meteo.com) was chosen instead
because it:

- Requires **no API key or sign-up**
- Is free for non-commercial use
- Returns plain JSON over HTTPS
- Has very low latency and high availability
- Offers a companion **Geocoding API** to convert a typed city name
  into latitude/longitude, which the main Forecast API needs

This made it ideal for a CLI tool that should work immediately after
cloning, with zero setup friction.

## 3. Architecture

The project follows a simple **separation of concerns** design,
split across four small modules instead of one large script:

| Module             | Responsibility                                               |
|---------------------|---------------------------------------------------------------|
| `main.py`           | Program flow — the menu loop, reading user input, and wiring the other modules together |
| `api_client.py`     | All HTTP communication with Open-Meteo (geocoding + forecast) |
| `weather_codes.py`  | Pure data/lookup logic — maps numeric WMO weather codes to human-readable text and emoji icons |
| `display.py`        | All `print()`-based terminal formatting, kept separate from logic |

This means, for example, the *visual* layout of the weather report can be
redesigned by editing only `display.py`, without touching any networking
code — and the networking layer could be swapped for a different
weather provider by editing only `api_client.py`.

## 4. Data Flow

1. User selects "Check current weather for a city" from the menu and
   types a city name (e.g. `Tezpur`).
2. `api_client.get_coordinates()` calls Open-Meteo's **Geocoding API**
   (`/v1/search?name=Tezpur`) and extracts the first matching result's
   latitude, longitude, region, and country.
3. `api_client.get_current_weather()` calls Open-Meteo's **Forecast
   API** (`/v1/forecast`) with those coordinates, requesting the
   `current` block with temperature, humidity, wind, pressure, and
   weather code.
4. `weather_codes.describe_weather_code()` converts the numeric
   `weather_code` (e.g. `2`) into a readable string + icon (e.g.
   `"Partly cloudy", "⛅"`).
5. `display.print_weather_report()` renders everything as a neatly
   aligned report box in the terminal.

## 5. Error Handling Strategy

A custom exception class, `WeatherAPIError`, is raised in
`api_client.py` for all *expected* failure cases:

- City name not found by the geocoding service
- Network/connection failure (timeout, DNS failure, etc.)
- Forecast API returning no usable data

`main.py` catches `WeatherAPIError` specifically and prints a clean,
user-friendly message via `display.print_error()` — the program never
crashes with a raw Python traceback for these cases. A broader
`except Exception` is also included as a final safety net so that
truly unexpected issues still produce a readable message instead of
crashing the whole CLI session.

Input is also validated before any network call is made — e.g. an
empty city name is rejected immediately with a clear message.

## 6. Key Design Decisions

- **No global state** — coordinates and weather data are passed
  explicitly between functions as return values/arguments, making the
  code easier to test and reason about.
- **Type hints** are used throughout (`-> dict`, `: float`, etc.) to
  make function contracts clear.
- **Docstrings** are included on every function, explaining purpose,
  arguments, and return values.
- **Units made explicit** — temperature in Celsius, wind speed in
  km/h — explicitly requested in the API call rather than relying on
  defaults, so behavior won't silently change if Open-Meteo's
  defaults ever change.
- **16-point compass conversion** for wind direction is computed
  manually (`_wind_direction_to_compass`) since the API only returns
  a numeric degree value.

## 7. Limitations & Possible Future Improvements

- Only fetches **current** conditions; a multi-day forecast could be
  added by requesting the `daily` parameter from the Forecast API.
- No caching — each lookup makes a fresh API call.
- No automated unit test suite is bundled in the repo (the project
  was manually tested with mocked API responses during development);
  a `tests/` folder using `pytest` and `unittest.mock` would be a
  natural next step.
- Currently single-city per lookup; could be extended to accept a
  comma-separated list of cities for a quick multi-city overview.

## 8. References

- Open-Meteo Forecast API docs: https://open-meteo.com/en/docs
- Open-Meteo Geocoding API docs: https://open-meteo.com/en/docs/geocoding-api
- WMO Weather interpretation codes: documented on the Open-Meteo docs page above
