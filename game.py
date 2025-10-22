import streamlit as st
import requests

API_KEY = '3d50b594ddf9b871cc8ea27507935690'
BASE_URL = 'https://api.openweathermap.org/data/2.5/weather'

def get_weather(city):
    # ✅ Custom city override
    if city.lower() == "randiabazz":
        return {
            'city': "Randiabazz",
            'temperature': 30,
            'description': "Sunny",
            'humidity': 40,
            'wind_speed': 3.5
        }

    # ✅ API call for real cities
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric'
    }
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        weather = {
            'city': data['name'],
            'temperature': data['main']['temp'],
            'description': data['weather'][0]['description'],
            'humidity': data['main']['humidity'],
            'wind_speed': data['wind']['speed']
        }
        return weather
    else:
        return None

# Streamlit UI
st.title("🌤️ Weather App")
city = st.text_input("Enter a city name")

if city:
    weather = get_weather(city)
    if weather:
        st.subheader(f"Weather in {weather['city']}")
        st.write(f"**Temperature:** {weather['temperature']} °C")
        st.write(f"**Description:** {weather['description'].title()}")
        st.write(f"**Humidity:** {weather['humidity']}%")
        st.write(f"**Wind Speed:** {weather['wind_speed']} m/s")
    else:
        st.error("City not found. Please enter a valid city name.")
