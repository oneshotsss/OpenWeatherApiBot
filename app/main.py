from fastapi import FastAPI
import requests
from app.config import api_key


app = FastAPI()

@app.get("/weather")
def read_weather(city: str = "Kyiv"):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()

    if response.status_code != 200:
        return {"error": f"City '{city}' not found"}

    temp_c = round(data["main"]["temp"])
    temp_f = round(temp_c*9/5 + 32)
    status = data["weather"][0]["description"]
    humidity = data["main"]["humidity"]
    pressure = data["main"]["pressure"]

    return {"city": city, "temperature C": temp_c,"temperature F": temp_f, "status": status, "humidity": humidity, "pressure": pressure}