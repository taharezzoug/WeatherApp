# Weather App

A simple Python desktop weather application that lets the user search for a city or enter coordinates, fetch weather data from the Open-Meteo API, and display the result as a Matplotlib graph.

The app uses a Tkinter interface for the input windows, stores city coordinates from `worldcities.csv`, fetches current, hourly, or daily weather data, and visualizes temperature and precipitation.

## Features

- Search for a city from a local city database
- Search by direct latitude and longitude coordinates
- Fetch current temperature for the selected location
- Choose whether to display:
  - temperature
  - precipitation
  - or both
- Fetch weather data for past and future days
- Automatically use hourly data for short ranges
- Automatically use daily data for longer ranges
- Plot the weather data using Matplotlib
- Generate a `cities.json` file from `worldcities.csv`
- Delete the temporary weather CSV file after plotting

## Project structure

```text
.
├── main.py                 # Main entry point of the application
├── city_search.py          # First Tkinter window: city or coordinate selection
├── fetch.py                # Second Tkinter window: weather options and API fetching
├── plot.py                 # Matplotlib visualization of the fetched weather data
├── world.py                # Converts worldcities.csv into a country/city coordinate map
├── worldcities.csv         # City database with countries and coordinates
├── cities.json             # Generated city/coordinate JSON file
├── start_dependencies.sh   # Installs required Python packages and runs the app
└── delete.py               # Small standalone Open-Meteo test/example script
```

## Requirements

You need Python 3 and the following Python libraries:

- `matplotlib`
- `numpy`
- `pandas`
- `openmeteo_requests`
- `requests_cache`
- `retry_requests`

You also need Tkinter. On many Linux systems, Tkinter is installed separately:

```bash
sudo apt install python3-tk
```

## Installation

Clone the repository:

```bash
git clone git@github.com:taharezzoug/YOUR-REPOSITORY-NAME.git
cd YOUR-REPOSITORY-NAME
```

Install the Python dependencies:

```bash
pip install matplotlib numpy pandas openmeteo_requests requests_cache retry_requests
```

Or run the provided script:

```bash
bash start_dependencies.sh
```

The script checks whether the required libraries are installed, installs missing ones, and then runs `main.py`.

## Usage

Run the application with:

```bash
python3 main.py
```

Or use the helper script:

```bash
bash start_dependencies.sh
```

### Step 1: Choose a location

The first window lets you choose the location in two ways:

1. **Library search**
   - Select `Library`.
   - Type a city or country name.
   - Press `Enter` to show suggestions.
   - Select a city from the list.
   - Click `Submit`.

2. **Coordinates**
   - Select `Coordinates`.
   - Enter latitude and longitude in this format:

```text
47.24, 6.02
```

Then click `Submit`.

### Step 2: Choose weather parameters

The second window lets you choose:

- temperature
- precipitation
- number of forecast days
- number of past days

Both day fields should be filled in. Use `0` if you do not want future or past days.

Example:

```text
Forecast: 2
Past Days: 0
```

Then click `Enter`.

### Step 3: View the graph

After fetching the data, the app opens a Matplotlib graph.

For short time ranges, the graph uses hourly data. For longer time ranges, the graph uses daily data with minimum temperature, maximum temperature, and precipitation sum.

## How it works

1. `main.py` loads city data from `worldcities.csv` using `world.py`.
2. `city_search.py` opens a Tkinter window where the user selects a city or enters coordinates.
3. `fetch.py` fetches weather data from the Open-Meteo API.
4. The fetched data is saved temporarily as a CSV file.
5. `plot.py` reads the CSV file and displays a graph.
6. `main.py` deletes the temporary CSV file after plotting.

## Notes

- An internet connection is required because weather data is fetched from the Open-Meteo API.
- `worldcities.csv` must be present in the same folder as `main.py`.
- `cities.json` is generated automatically from `worldcities.csv`.
- The temporary weather CSV file is deleted automatically after the graph is displayed.
- The app is designed as a desktop GUI application, so it should be run in an environment that supports Tkinter windows.

## Example run

```bash
python3 main.py
```

Then:

1. Select `Library`.
2. Type `Besancon`.
3. Press `Enter`.
4. Select `Besancon, France`.
5. Click `Submit`.
6. Choose temperature and/or precipitation.
7. Enter forecast and past days.
8. Click `Enter` to display the graph.
