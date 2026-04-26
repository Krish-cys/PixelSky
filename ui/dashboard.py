import streamlit as st
import pandas as pd
import pydeck as pdk
import altair as alt
import speech_recognition as sr
import streamlit as st
import pandas as pd
import pydeck as pdk
import altair as alt
import speech_recognition as sr
import threading
import time
import sys, os

# Add parent folder to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Correct imports
from core.llm_engine import generate_response
from core.planner import load_forecast, planner_summary
from core.wake_word import wake_word_listener   # <-- fixed path


st.set_page_config(page_title="PixelSky Dashboard", layout="wide")

def voice_input():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("🎤 Listening... Speak the city name")
        audio = r.listen(source, timeout=5)
    try:
        text = r.recognize_google(audio)
        st.success(f"You said: {text}")
        return text
    except Exception:
        st.error("Sorry, could not recognize speech")
        return None

def start_wake_word():
    greeting = wake_word_listener()
    if greeting:
        st.success(greeting)   # PixelSky greets you
        city = voice_input()
        if city:
            st.session_state['city'] = city


if "intro_done" not in st.session_state:
    st.markdown("<h1 style='text-align:center;'>✨ PixelSky ✨</h1>", unsafe_allow_html=True)
    time.sleep(2)
    st.session_state.intro_done = True
    st.rerun()

view = st.sidebar.radio("Choose a view:", ["Dashboard", "Planner"])

if view == "Dashboard":
    st.header("Weather Assistant 🌤️")
    city = st.text_input("Enter any city:", st.session_state.get('city', "Coimbatore"))

    if st.button("🎤 Speak City"):
        spoken = voice_input()
        if spoken:
            city = spoken

    if st.button("🎤 Enable Wake Word"):
        threading.Thread(target=start_wake_word, daemon=True).start()

    if city:
        df = load_forecast(city=city)
        st.dataframe(df)
        if not df.empty and "error" not in df.columns:
            data = {
                "temp": df.iloc[0]["Temperature"],
                "condition": "Rainy" if df.iloc[0]["RainChance"] > 50 else "Clear",
                "humidity": 60,
                "wind_speed": df.iloc[0]["WindSpeed"]
            }
            reply = generate_response(data, city)
            st.markdown(f"**{reply}**")

elif view == "Planner":
    st.header("Weekly Planner 🌱")
    city = st.text_input("Enter city for planner:", "Coimbatore")
    df = load_forecast(city=city)
    st.dataframe(df)

    st.subheader("Summary")
    for line in planner_summary(df):
        st.write(line)

    st.subheader("Interactive Map")
    initial_view = pdk.ViewState(latitude=20.5937, longitude=78.9629, zoom=4)
    cities = {
        "Coimbatore": (11.0168, 76.9558),
        "Chennai": (13.0827, 80.2707),
        "Delhi": (28.7041, 77.1025),
        "Mumbai": (19.0760, 72.8777),
        "New York": (40.7128, -74.0060),
        "Tokyo": (35.6762, 139.6503),
        "Paris": (48.8566, 2.3522)
    }
    points = pd.DataFrame([{"lat": lat, "lon": lon, "city": name} for name, (lat, lon) in cities.items()])
    layer = pdk.Layer("ScatterplotLayer", data=points, get_position='[lon, lat]', get_color='[0, 200, 255, 160]', get_radius=50000, pickable=True)
    r = pdk.Deck(layers=[layer], initial_view_state=initial_view, tooltip={"text": "{city}"})
    st.pydeck_chart(r)

    selected = st.selectbox("Choose location:", list(cities.keys()))
    lat, lon = cities[selected]
    df = load_forecast(lat=lat, lon=lon)
    st.dataframe(df)

    st.subheader("City Summary")
    for line in planner_summary(df):
        st.write(line)

    st.subheader("Weekly Trends 📊")
