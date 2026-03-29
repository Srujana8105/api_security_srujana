import os
import requests
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
API_KEY = os.getenv("API_KEY")

city = input("Enter city name: ")
# We avoid logging user location data to protect privacy (data minimization principle)

# API URL
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        temp = data['main']['temp']
        weather = data['weather'][0]['description']

        print(f"Temperature: {temp}°C")
        print(f"Weather: {weather}")

    elif response.status_code == 429:
        print("Too many requests. Please try again later.")

    else:
        print("Error fetching data. Check city name or API key.")

except Exception as e:
    print("Something went wrong:", e)