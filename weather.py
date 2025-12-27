from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "c9440913f498d642f1d0c413e566c36d"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None

    if request.method == "POST":
        city = request.form.get("city", "").strip()

        if not city:
            error = "Please enter a city name"
        else:
            params = {
                "q": city,
                "appid": API_KEY,
                "units": "metric",
            }

            response = requests.get(BASE_URL, params=params, timeout=10)
            data = response.json()

            if response.status_code == 200:
                weather = {
                    "city": data["name"],
                    "temperature": data["main"]["temp"],
                    "humidity": data["main"]["humidity"],
                    "description": data["weather"][0]["description"].title(),
                }
            else:
                error = "City not found"

    return render_template(
        "index.html",
        weather=weather,
        error=error,
    )


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
