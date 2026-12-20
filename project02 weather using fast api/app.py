import requests
# ye import request generallu open weather aur hmare code ke bich batchit krta hai
# api---application programming interface

api_key="a132a64be848789b20d1c4cd64c652fb"

city = "Robertsganj"

url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
weather=requests.get(url)

data=weather.json()
# json means-java script object notation(jisse api key hme answer bhejta hai)
print("City", city)
print("Country",data["sys"]["country"])
print("Temprature",data["main"]["temp"])
print("Humidity",data["main"]["humidity"])
print("Wind Speed",data["wind"]["speed"])
print("Weather",data["weather"][0]["description"])

