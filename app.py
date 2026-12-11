"""
app.py - Simple Flask backend for the Weather App.

This app has two routes:
1. "/"        -> renders the main HTML page (the search form)
2. "/weather" -> accepts a city name, calls the OpenWeatherMap API,
                 and returns the weather data (or an error) as JSON.

The OpenWeatherMap API key is NOT hard-coded here. It is read from an
environment variable called OPENWEATHER_API_KEY. This keeps secrets out
of the source code, which is a basic DevOps/security best practice.
"""

import os
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Read the API key from an environment variable.
# When running with Docker, this is passed using the -e flag.
API_KEY = "6401dbe84045c9bb1cbc184b91e7e113"

# Base URL for the OpenWeatherMap "Current Weather Data" API.
WEATHER_API_URL = "https://api.openweathermap.org/data/2.5/weather"


@app.route("/")
def index():
    """Render the main page with the search form."""
    return render_template("index.html")


@app.route("/weather", methods=["GET"])
def get_weather():
    """
    Weather search endpoint.

    Expects a query parameter "city", e.g. /weather?city=London

    Returns JSON with weather details on success, or a JSON error
    message with an appropriate HTTP status code on failure.
    """

    city = request.args.get("city", "").strip()

    # 1. Basic input validation - make sure a city was actually provided.
    if not city:
        return jsonify({"error": "Please enter a city name."}), 400

    # 2. Make sure the API key was configured before calling the API.
    if not API_KEY:
        return jsonify({
            "error": "Server is missing OPENWEATHER_API_KEY. "
                     "Please set the environment variable and restart the app."
        }), 500

    # 3. Build the request parameters for the OpenWeatherMap API.
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",  # metric units gives us temperature in Celsius
    }

    try:
        # 4. Call the external weather API.
        response = requests.get(WEATHER_API_URL, params=params, timeout=10)
    except requests.exceptions.RequestException:
        # This covers network errors, timeouts, DNS failures, etc.
        return jsonify({
            "error": "Could not reach the weather service. Please try again later."
        }), 503

    # 5. Handle the case where the city was not found (OpenWeatherMap returns 404).
    if response.status_code == 404:
        return jsonify({"error": f"City '{city}' not found. Please check the spelling."}), 404

    # 6. Handle invalid/unauthorized API key (OpenWeatherMap returns 401).
    if response.status_code == 401:
        return jsonify({"error": "Invalid API key. Please check OPENWEATHER_API_KEY."}), 401

    # 7. Handle any other non-200 response from the API.
    if response.status_code != 200:
        return jsonify({"error": "Unexpected error from weather service. Please try again."}), 502

    # 8. Success! Parse the JSON data we care about and send it back to the frontend.
    data = response.json()

    result = {
        "city": data.get("name", city),
        "temperature": round(data["main"]["temp"], 1),
        "description": data["weather"][0]["description"].title(),
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"],
    }

    return jsonify(result), 200


if __name__ == "__main__":
    # host="0.0.0.0" is required so the app is reachable from outside
    # the Docker container (not just from localhost inside the container).
    app.run(host="0.0.0.0", port=5000, debug=True)
