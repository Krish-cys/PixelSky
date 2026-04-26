import requests

def get_weather(city):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=your_openweather_key&units=metric"
        response = requests.get(url).json()
        return {
            "temp": response["main"]["temp"],
            "condition": response["weather"][0]["description"],
            "humidity": response["main"]["humidity"],
            "wind_speed": response["wind"]["speed"]
        }
    except Exception as e:
        return {"error": str(e)}
