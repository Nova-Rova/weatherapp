from pyowm import OWM
from dotenv import load_dotenv
import os
load_dotenv()
API_KEY = os.getenv("API_KEY")
location = input("Enter your locaton for a weather forcast: ")

owm = OWM(API_KEY)
mgr = owm. weather_manager()
try:
    observation = mgr.weather_at_place(location.upper())
    weather = observation.weather
    weather_status = weather.detailed_status
    weather_wind_speed = weather.wind()["speed"]
    weather_wind_direction = weather.wind()["deg"]
    weather_humidity = weather.humidity
    weather_temperature_celsius = weather.temperature("celsius")["temp"]
    weather_temperature_fahrenheit = weather.temperature("fahrenheit")["temp"]
    print("Here’s your weather update for today:\n")
    print(f"The current weather conditions are {weather_status},")
    print(f"with a temperature of {weather_temperature_celsius}°C ({weather_temperature_fahrenheit}°F).")
    print(f"Winds are gentle, blowing from the {weather_wind_direction} at {weather_wind_speed} km/h,")
    print(f"making for a pleasant breeze. Humidity is at {weather_status}%, so it feels comfortably mild outside.\n")
    print(f"Humidity will stay around {weather_humidity}%.\n")
    print("That’s your quick weather update for today! Stay comfortable and enjoy the day!")
except Exception as e:
    print(f"hmm somthing went wrong error code: {e}")