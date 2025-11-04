import requests

city_name= input("Anna hakusana: ")
api_key = "53da5427ac97daa000c589a695242c13"
pyyntö = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric"
vastaus = requests.get(pyyntö).json()
print(vastaus)

