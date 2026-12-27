import requests
import os
from dotenv import load_dotenv
from rich.console import Console
from storage import load_data, save_data

console = Console()

load_dotenv()                            # читает .env в переменные окружения
currencies = os.getenv("CURRENCIES", "USD")     # "USD,EUR,PLN" — это строка

RATES_FILE = "rates.json"  # файл для хранения курсов валют



def get_rates(code):
    url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
    try:
        response = requests.get(url, params={"valcode": code}, timeout=10)
        if response.status_code != 200:
            console.print(f"Ошибка при получении курсов валют: {response.status_code}", style="bold red")
            return None
        data = response.json()
        if not data:
            console.print(f"Курс для валюты {code} не найден.", style="bold red")
            return None
        return data[0]['rate'], data[0]['exchangedate']

    except (requests.ConnectionError, requests.Timeout):
        console.print("Нет связи с сервером НБУ.", style="bold red")
    return None

def main():
    history = load_data(RATES_FILE)  # загружаем историю курсов из файла
    codes = [code.strip() for code in currencies.split(",")]
    for code in codes:
        result = get_rates(code)
        if result:
            rate, exchangedate = result
            console.print(f"1 {code} = {rate} грн (курс НБУ на {exchangedate})")
            if code not in history:
                history[code] = {}
            history[code][exchangedate] = rate
    save_data(history, RATES_FILE)  # сохраняем обновлённую историю курсов в файл

if __name__ == "__main__":
    main()