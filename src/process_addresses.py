import time
from pathlib import Path

import pandas as pd

from src.geocoder import geocode_address

# Пути (относительно корня проекта)
INPUT_FILE = Path("data/Беноково.xlsx")
OUTPUT_CSV = Path("benokovo_geocoded.csv")

# Пауза между запросами (сек) — чтобы не превысить лимит 1000/сутки
SLEEP_BETWEEN = 0.25


def process_all():
    print(f"Читаю {INPUT_FILE}...")
    df = pd.read_excel(INPUT_FILE)

    # Приводим колонки к единому виду (на случай пробелов/регистра)
    df.columns = [str(c).strip().lower() for c in df.columns]
    required = {"улица", "дом", "литера"}
    if not required.issubset(df.columns):
        raise ValueError(f"Ожидались колонки {required}, найдены {set(df.columns)}")

    # Заполняем пропуски в литере
    df["литера"] = df["литера"].fillna("").astype(str).str.strip()

    results = []
    total = len(df)

    for idx, row in df.iterrows():
        street = str(row["улица"]).strip()
        house = str(row["дом"]).strip()
        letter = row["литера"]

        # Пропускаем пустые строки
        if not street or not house:
            print(f"[{idx+1}/{total}] Пропуск пустой строки")
            continue

        print(f"[{idx+1}/{total}] Геокодирую: {street} {house}{letter}")
        geo = geocode_address(street, house, letter)

        if geo:
            results.append({
                "label": f"{street} {house}{letter}".strip(),
                "street": street,
                "house": f"{house}{letter}".strip(),
                "lat": geo["lat"],
                "lon": geo["lon"],
                "precision": geo["precision"],
            })
        else:
            results.append({
                "label": f"{street} {house}{letter}".strip(),
                "street": street,
                "house": f"{house}{letter}".strip(),
                "lat": None,
                "lon": None,
                "precision": "not_found",
            })

        time.sleep(SLEEP_BETWEEN)

    out_df = pd.DataFrame(results)
    out_df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")
    print(f"\nГотово. Сохранено {len(out_df)} строк в {OUTPUT_CSV}")


if __name__ == "__main__":
    process_all()