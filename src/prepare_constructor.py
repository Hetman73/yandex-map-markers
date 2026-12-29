import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")
INPUT_CSV = DATA_DIR / "benokovo_geocoded.csv"
OUTPUT_CSV = DATA_DIR / "benokovo_for_constructor.csv"

df = pd.read_csv(INPUT_CSV)

# Формируем файл под шаблон Конструктора:
# 1. Широта, 2. Долгота, 3. Описание, 4. Подпись, 5. Номер
out = pd.DataFrame({
    "Широта": df["lat"],
    "Долгота": df["lon"],
    "Описание": df["street"] + ", " + df["house"],  # например: "Набережная, 1"
    "Подпись": df["label"],                          # например: "Набережная 1"
    "Номер": "",                                     # можно оставить пустым
})

# Сохраняем с разделителем-запятой и кодировкой UTF-8 (для русских букв)
out.to_csv(OUTPUT_CSV, index=False, sep=",", encoding="utf-8-sig")
print(f"Готово: {OUTPUT_CSV}")