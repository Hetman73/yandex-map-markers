import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

GEOCODER_API_KEY = os.getenv("GEOCODER_API_KEY", "")
GEOCODER_URL = "https://geocode-maps.yandex.ru/1.x/"

# Подсказка региона — можно менять для других населённых пунктов
REGION_HINT = "Краснодарский край, Мостовский район, станица Андрюки"


def geocode_address(street: str, house: str, letter: str = "") -> dict | None:
    """
    Геокодирует один адрес через Яндекс.Геокодер.
    Возвращает dict: {'lat': float, 'lon': float, 'precision': str} или None.
    """
    if not GEOCODER_API_KEY:
        raise RuntimeError("GEOCODER_API_KEY не задан в .env")

    house_full = f"{house}{letter}".strip()
    query = f"{REGION_HINT}, {street}, {house_full}"

    params = {
        "apikey": GEOCODER_API_KEY,
        "geocode": query,
        "format": "json",
        "results": 1,
        "lang": "ru_RU",
    }

    try:
        resp = requests.get(GEOCODER_URL, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
    except requests.RequestException as e:
        print(f"[ERROR] {query}: {e}")
        return None

    try:
        members = data["response"]["GeoObjectCollection"]["featureMember"]
        if not members:
            print(f"[NOT FOUND] {query}")
            return None

        geo = members[0]["GeoObject"]
        pos = geo["Point"]["pos"]
        lon_str, lat_str = pos.split()
        lat, lon = float(lat_str), float(lon_str)
        precision = geo["metaDataProperty"]["GeocoderMetaData"]["precision"]

        return {"lat": lat, "lon": lon, "precision": precision}
    except (KeyError, IndexError, ValueError) as e:
        print(f"[PARSE ERROR] {query}: {e}")
        return None


if __name__ == "__main__":
    # Тест на одном адресе (запускать из корня проекта: python -m src.geocoder)
    result = geocode_address("Набережная", "1")
    print("Результат:", result)
    time.sleep(0.25)