from weather_api import get_current_weather, get_forecast
from utils import extract_city, format_weather, generate_advice


def detect_intent(query):
    query = query.lower()

    if "tomorrow" in query or "forecast" in query:
        return "forecast"
    else:
        return "current"


def generate_response(query):
    intent = detect_intent(query)
    city = extract_city(query)

    # CURRENT WEATHER + SMART ADVICE
    if intent == "current":
        data = get_current_weather(city)

        if data.get("cod") != 200:
            return "❌ City not found"

        desc = data['weather'][0]['description']
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        wind = data['wind']['speed']

        weather_info = format_weather(city, desc, temp, humidity, wind)
        advice = generate_advice(temp, desc, humidity, wind)

        return weather_info + "\n🤖 Suggestions:\n" + advice

    # FORECAST
    elif intent == "forecast":
        data = get_forecast(city)

        if data.get("cod") != "200":
            return "❌ City not found"

        temp = data["list"][0]["main"]["temp"]
        desc = data["list"][0]["weather"][0]["description"]

        return f"📅 Tomorrow in {city}: {temp}°C, {desc}"