import datetime
import webbrowser
import requests
import random

WEATHER_API_KEY = "YOUR_OPENWEATHERMAP_KEY"

def get_time():
    now = datetime.datetime.now()
    return f"It's {now.strftime('%I:%M %p')}"

def get_date():
    now = datetime.datetime.now()
    return f"Today is {now.strftime('%A, %B %d, %Y')}"

def get_weather(city="Karachi"):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
        data = requests.get(url).json()
        desc = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        return f"Weather in {city}: {desc}, {temp}°C"
    except:
        return "Couldn't fetch weather right now."

def tell_joke():
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why did the Python programmer get lost? Because they used the wrong path.",
        "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads.",
    ]
    return random.choice(jokes)

def open_site(command):
    sites = {
        "youtube": "https://youtube.com",
        "google": "https://google.com",
        "github": "https://github.com",
        "gmail": "https://gmail.com",
    }
    for name, url in sites.items():
        if name in command:
            webbrowser.open(url)
            return f"Opening {name}"
    return None
