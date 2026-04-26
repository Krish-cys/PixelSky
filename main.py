from core.weather_api import get_weather
from core.llm_engine import generate_response
from core.voice_interface import listen, speak

def run():
    speak("Hello, I am PixelSky. Which city do you want the forecast for?")
    city = listen()
    weather = get_weather(city)
    if "error" not in weather:
        response = generate_response(weather, f"Weather in {city}")
        speak(response)
    else:
        speak("Sorry, I couldn't fetch the weather.")

if __name__ == "__main__":
    run()
