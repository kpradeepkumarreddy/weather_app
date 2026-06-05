import requests
from dotenv import load_dotenv
import os
from pprint import pprint

load_dotenv()

def get_current_weather():
    print("****** Get Current Weather Conditions *******")
    city = input("\nEnter your city name:\n")

    try:
        api_key = os.getenv("API_KEY")
        if not api_key:
            print("API_KEY not found. Check your .env file.")
            return
        
        request_url=f'https://api.openweathermap.org/data/2.5/weather?appid={api_key}&q={city}&units=metric'
        weather_data = requests.get(request_url, timeout=10).json()
        
        # pprint(weather_data)
        if weather_data['cod'] == 200:
            print(f"\nCurrent weather for {weather_data['name']}")
            print(f"Temperature is {weather_data['main']['temp']}\n")
        else:
            print(f"{city} -> {weather_data['message']}")
    except KeyError as key_error:
        print(f"Missing key in API response: {key_error}")
    except Exception as e:
        print(f"Unexpected error: {e}")     


if __name__ == "__main__":
    get_current_weather()