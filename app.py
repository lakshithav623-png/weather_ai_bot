from flask import Flask, request, render_template
import requests

app = Flask(__name__)

WEATHER_API_KEY = "a19d8db26774b976efb28256c5833fb8"

@app.route("/", methods=["GET", "POST"])
def index():
    report = ""

    if request.method == "POST":
        city = request.form.get("city")

        if city:
            url = "https://api.openweathermap.org/data/2.5/weather"
            params = {
                "q": city,
                "appid": WEATHER_API_KEY,
                "units": "metric"
            }

            try:
                response = requests.get(url, params=params)
                data = response.json()

                if response.status_code != 200:
                    report = f"Error: {data.get('message', 'City not found')}"
                else:
                    temp = data["main"]["temp"]
                    humidity = data["main"]["humidity"]
                    condition = data["weather"][0]["description"].capitalize()
                    wind = data["wind"]["speed"]

                    report = (
                        f"Weather in {city}:\n"
                        f"🌡 Temperature: {temp}°C\n"
                        f"💧 Humidity: {humidity}%\n"
                        f"🌬 Wind Speed: {wind} m/s\n"
                        f"☁ Condition: {condition}\n\n"
                        f"Have a great day and stay safe!"
                    )

            except Exception as e:
                report = f"An error occurred: {e}"

    return render_template("index.html", report=report)

if __name__ == "__main__":
    app.run(debug=True)
