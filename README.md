# 🌦️ Weather App (CLI)

A simple, dependency-light command-line application that lets a user
type the name of any city in the world and instantly see its **current
weather conditions** — temperature, feels-like temperature, humidity,
wind, and pressure — fetched live from a free weather API.

---

## 📋 Internship Submission Details

| Field           | Value                          |
|------------------|---------------------------------|
| **Intern ID**     | CTTS088                        |
| **Full Name**     | Vimal Prakash Tripathi         |
| **No. of Weeks**  | 4 weeks                        |
| **Project Name**  | Weather App (CLI)              |
| **Project Scope** | Build a Python command-line tool that fetches and displays real-time current weather data for any user-specified city, with input validation, error handling, and clean formatted output. |

---

## ✨ Features

- 🔍 Search current weather by **city name** (no need to know coordinates)
- 🌡️ Displays temperature, "feels like" temperature, humidity, wind speed & direction, and atmospheric pressure
- 🧭 Wind direction converted to readable compass points (e.g. `SE`, `NW`)
- ☁️ Human-readable weather condition (e.g. "Partly cloudy") with a matching icon
- ⚠️ Graceful error handling for invalid city names, empty input, and network failures
- 🔁 Simple menu-driven loop — check multiple cities without restarting the program
- 🔑 **No API key required** — uses the free [Open-Meteo](https://open-meteo.com) API

---

## 🛠️ Tech Stack

- **Language:** Python 3.9+
- **Library:** [`requests`](https://pypi.org/project/requests/) — for HTTP calls
- **API:** [Open-Meteo](https://open-meteo.com) — free Geocoding API + Weather Forecast API (no key, no signup, no rate-limit headaches for personal projects)

---

## 📂 Project Structure

```
weather-app-cli/
├── src/
│   ├── main.py            # Entry point — menu loop & program flow
│   ├── api_client.py      # All network calls to the Open-Meteo API
│   ├── weather_codes.py   # Maps numeric weather codes to readable text/icons
│   └── display.py         # All terminal output formatting
├── screenshots/
│   ├── 01_successful_weather_lookup.png
│   └── 02_invalid_city_error_handling.png
├── docs/
│   └── DOCUMENTATION.md   # Detailed technical documentation
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/weather-app-cli.git
cd weather-app-cli
```

### 2. (Optional but recommended) Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
cd src
python main.py
```

---

## 🖥️ Usage

```
==============================================
              WEATHER APP (CLI)               
 Powered by Open-Meteo  |  No API key needed  
==============================================

MENU
  1. Check current weather for a city
  2. Exit
Choose an option (1-2): 1

Enter city name: Tezpur

----------------------------------------------
 ⛅  Weather in Tezpur, Assam, India
----------------------------------------------
 Condition     : Partly cloudy
 Temperature   : 31.4 °C
 Feels like    : 35.2 °C
 Humidity      : 78%
 Wind          : 12.3 km/h SE
 Pressure      : 1004.2 hPa
 Observed at   : 2026-06-19T12:00
----------------------------------------------
```

If a city can't be found, the app shows a clear error instead of crashing:

```
Enter city name: Atlantissss

[ERROR] No city found matching "Atlantissss". Please check the spelling.
```

---

## 📸 Screenshots

See the [`screenshots/`](./screenshots) folder for output examples:
- Successful weather lookup
- Invalid city / error handling

---

## 📖 Documentation

Full technical documentation (module breakdown, API details, design
decisions) is available in [`docs/DOCUMENTATION.md`](./docs/DOCUMENTATION.md).

---

## 🙋 Author

**Vimal Prakash Tripathi**
Intern ID: CTTS088
