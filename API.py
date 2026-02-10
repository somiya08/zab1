import requests
APIKEY = "3178deb920c81e2976baf5565cc14dfe"
City = input("Enter a city to get its weather report ..")
data = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={City}&appid={APIKEY}")
responseData=data.json()
print(responseData)
print()
print(f"{City} has temperature of =>",responseData["main"]["temp"],"k")
print(f"{City}has Humidity of =>",responseData["main"]["humidity"],"%")