import requests

api_key = "7c9500c2cc1d6079c0dff279b25458bd"

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(url)

data = response.json()

print("City:", data["name"])
print("Approx Temperature:", data["main"]["temp"], "°C")
print("Approx Humidity:", data["main"]["humidity"], "%")
print("Weather:", data["weather"][0]["description"])
