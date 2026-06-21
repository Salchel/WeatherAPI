import requests
from dotenv import load_dotenv
import os

load_dotenv()

key = os.environ.get("API_KEY")

def get_weather(city, key):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": key,
        "units": "metric",
        "lang": "ru"
    }

    try:
        response = requests.get(url, params = params, timeout = 5)

        if response.status_code == 200:
            data = response.json()

            return {
                "Город: ": data['name'],
                "Описание: ": data['weather'][0]['description'],
                "Температура: ": f"{data['main']['temp']} По цельсию",
                "Влажность: ": f"{data['main']['humidity']}%",
                "ветер": f"{data['wind']['speed']} Метров в секунду"
            }
        
        elif response.status_code == 401:
            return ('Ошибка: Был указан неверный API-Key.')
        elif response.status_code == 404:
            return (f'Ошибка: Город "{city}" не найден.')
        else:
            return (f'Неизвестная ошмбка. Код статуса: {response.status.code}.')
        
    except requests.exceptions.Timeout:
        return ("Ошибка: Долгое ожидание.")
    except Exception as e:
        return (f"Необработанная ошибка: {str(e)}")
    

test = get_weather("Moscow", key)
print(test)