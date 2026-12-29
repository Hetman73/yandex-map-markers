from pathlib import Path
import json
import pandas as pd

SRC_DIR = Path(__file__).resolve().parent
ROOT_DIR = SRC_DIR.parent
DATA_DIR = ROOT_DIR / "data"

TEMPLATE_FILE = SRC_DIR / "template.html"
CSV_FILE = DATA_DIR / "benokovo_geocoded.csv"
OUTPUT_HTML = DATA_DIR / "benokovo_map.html"

CENTER = [44.419939, 40.677698]
ZOOM = 15


def generate():
    df = pd.read_csv(CSV_FILE)
    df = df.dropna(subset=["lat", "lon"])

    markers = []
    for _, row in df.iterrows():
        markers.append({
            "label": str(row["label"]),
            "street": str(row["street"]),
            "house": str(row["house"]),
            "lat": float(row["lat"]),
            "lon": float(row["lon"]),
        })

    template = TEMPLATE_FILE.read_text(encoding="utf-8")
    html = template.replace("__MARKERS_JSON__", json.dumps(markers, ensure_ascii=False))
    html = html.replace("__CENTER__", json.dumps(CENTER))
    html = html.replace("__ZOOM__", str(ZOOM))

    OUTPUT_HTML.write_text(html, encoding="utf-8")
    print(f"Готово. Меток: {len(markers)}. Файл: {OUTPUT_HTML}")


if __name__ == "__main__":
    generate()