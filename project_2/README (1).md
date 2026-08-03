# INTERNSHIP TASK 2: API Integration — Weather Search App

## Overview
This project fetches live weather data from a public weather API and displays
it in the terminal. The user can search for any city by name, and the app
shows the current temperature, wind speed, and weather condition.

## Goal
Fetch API data using the `requests` module and display results properly.

## Features
- Search weather by typing any city name
- Uses the free **Open-Meteo API** (no API key or signup required)
- Converts city name to coordinates using a geocoding API
- Parses the JSON response and displays readable output
- Handles invalid city names gracefully
- Repeats in a loop so multiple cities can be searched, until the user types `exit`

## Technologies Used
- Python 3
- `requests` module
- Open-Meteo Geocoding API
- Open-Meteo Weather Forecast API

## Requirements
Install the `requests` library before running:
```
pip install requests
```

## How It Works
1. The user types a city name.
2. The app calls the **Geocoding API** to convert the city name into
   latitude/longitude coordinates.
3. It then calls the **Weather API** with those coordinates.
4. The JSON response is parsed and displayed as temperature, wind speed,
   and weather condition.
5. The user can search another city, or type `exit` to quit.

## Running the Project
```
python weather_app.py
```

## Example Output
```
=== Weather Search App ===
Type a city name to check its current weather.
Type 'exit' to quit.

Enter city name: London

Searching for 'London'...
----------------------------------------
Weather in London, United Kingdom
----------------------------------------
Temperature   : 18.4°C
Wind Speed    : 11.2 km/h
Condition     : Partly cloudy
Time          : 2026-07-17T14:00
----------------------------------------

Enter city name: exit
Goodbye!
```

## Learning Outcomes
This project helped me understand:
- Making HTTP requests with the `requests` module
- Parsing JSON API responses
- Working with public/free APIs
- Building simple search/filter functionality
- Basic error handling for invalid input

## Author
**KISHOR KUMAR DS**
B.Tech – Information Science & Engineering
Python Developer | Machine Learning Enthusiast

## License
This project is created for educational and learning purposes.
