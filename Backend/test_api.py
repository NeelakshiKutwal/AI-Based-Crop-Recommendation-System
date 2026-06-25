import requests


API_KEY = "b1b15e88fa797225412429c1c50c122a1"  

url = f"https://api.openweathermap.org/data/2.5/weather?q=Delhi&appid={API_KEY}&units=metric"
response = requests.get(url).json()

print("✅ API WORKING!" if response.get("main") else "❌ API KEY INVALID!")
print(f"Temperature: {response.get('main', {}).get('temp', 'N/A')}°C")
print(f"City: {response.get('name', 'N/A')}")