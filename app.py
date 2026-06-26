import requests
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")


st.set_page_config(page_title="weather App", page_icon="⛈️", layout="centered")

st.title("🌦️Weather App")

st.write("Enter your city name and click the button to get the current weather information.")

city = st.text_input("Enter the city name")


API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"



if st.button("Get Weather Information"):
    response = requests.get(API_URL)
    if response.status_code == 200:
        st.success("Data Fetched Successfully")
        data = response.json()
        name = data["name"]
        country = data["sys"]["country"]
        st.subheader(f"Weather data for {city}")
        #Fetch Data in variable

        tempreture = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        wind_speed = data["wind"]["speed"]

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Temperature", f"🌡️{tempreture}°C")
        col2.metric("Humidity", f"💧{humidity}%")
        col3.metric("Pressure", f"🔽{pressure} hPa")
        col4.metric("Wind Speed", f"🍃{wind_speed} m/s")

    else:
        st.error("Invalid City Name")
      

       

    
