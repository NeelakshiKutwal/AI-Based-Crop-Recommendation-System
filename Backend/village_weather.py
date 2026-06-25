import requests

def get_weather(village_name, api_key):

    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={village_name}&appid={api_key}&units=metric"
        response = requests.get(url)
        data = response.json()

        if response.status_code != 200:
            print(f"Error fetching weather for {village_name}: {data.get('message')}")
            return None, None, None

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        rainfall = data.get("rain", {}).get("1h", 0)  # mm of rain in last 1 hour
        return temperature, humidity, rainfall

    except Exception as e:
        print(f"Exception: {e}")
        return None, None, None

