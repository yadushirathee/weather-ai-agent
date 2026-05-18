def extract_city(query):
    words = query.split()
    return words[-1]


def format_weather(city, desc, temp, humidity, wind):
    return f"""
🌍 <b>{city.title()}</b><br>
☁️ Condition: {desc}<br>
🌡 Temperature: {temp}°C<br>
💧 Humidity: {humidity}%<br>
🌬 Wind: {wind} m/s
"""

def generate_advice(temp, desc, humidity, wind):
    desc = desc.lower()
    advice = []

    # 🌧 Rain condition
    if "rain" in desc or "drizzle" in desc:
        advice.append("☔ Carry an umbrella")

    # ☀️ Hot weather
    if temp > 32:
        advice.append("🔥 It's very hot, avoid going out in afternoon")
        advice.append("🧴 Use sunscreen")

    # 🥶 Cold weather
    if temp < 15:
        advice.append("🧥 Wear warm clothes")

    # 💧 Humidity
    if humidity > 80:
        advice.append("💧 High humidity, stay hydrated")

    # 🌬 Wind
    if wind > 10:
        advice.append("🌬 Strong winds, be careful outdoors")

    # 🌫 Fog / haze
    if "fog" in desc or "haze" in desc or "smoke" in desc:
        advice.append("😷 Air quality may be poor, consider mask")

    # Default
    if not advice:
        advice.append("✅ Weather looks good, enjoy your day!")

    return "\n".join(advice)