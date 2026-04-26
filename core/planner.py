import requests
import pandas as pd
import random
from config import OPENWEATHER_API_KEY

def get_soil_moisture(lat, lon):
    # Demo variability until NASA SMAP integration is wired
    return random.randint(30, 70)

def load_forecast(city=None, lat=None, lon=None):
    if city and not lat and not lon:
        geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={OPENWEATHER_API_KEY}"
        geo = requests.get(geo_url).json()
        if not geo:
            return pd.DataFrame([{"error": "City not found"}])
        lat, lon = geo[0]["lat"], geo[0]["lon"]

    url = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"
    data = requests.get(url).json()

    days, rain, temp, wind, soil = [], [], [], [], []
    for entry in data["list"][::8]:
        day = pd.to_datetime(entry["dt"], unit="s").strftime("%a")
        days.append(day)
        t = entry["main"]["temp"]
        temp.append(t)
        wind.append(entry["wind"]["speed"])
        pop = entry.get("pop", 0) * 100
        rain_volume = entry.get("rain", {}).get("3h", 0)
        rain_chance = int(min(100, pop + (rain_volume * 10)))
        rain.append(rain_chance)
        soil.append(get_soil_moisture(lat, lon))

    return pd.DataFrame({
        "Day": days,
        "RainChance": rain,
        "Temperature": temp,
        "WindSpeed": wind,
        "SoilMoisture": soil
    })

def planner_summary(df):
    summary = []
    for _, row in df.iterrows():
        mood = "🌧️ Rainy" if row["RainChance"] > 60 else "☀️ Clear"
        soil = "Wet" if row["SoilMoisture"] > 60 else "Dry"
        summary.append(
            f"{row['Day']}: {mood}, Temp {row['Temperature']}°C, "
            f"Wind {row['WindSpeed']} m/s, Soil {soil}"
        )
    return summary
