import json
from pathlib import Path
from datetime import datetime
import requests
import os
from dotenv import load_dotenv

load_dotenv()

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
RAW_DIR = DATA_DIR / "raw"
IMG_DIR = DATA_DIR / "images"

RAW_DIR.mkdir(parents=True, exist_ok=True)
IMG_DIR.mkdir(parents=True, exist_ok=True)

def extract_nasa_apod():
    api_key = os.getenv("NASA_API_KEY")

    url = "https://api.nasa.gov/planetary/apod"
    params = {
        "api_key": api_key
    }

    resp = requests.get(url, params=params)
    resp.raise_for_status()
    data = resp.json()

    filename = RAW_DIR / f"nasa_apod_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filename.write_text(json.dumps(data, indent=2))
    print(f"Saved raw NASA APOD JSON: {filename}")

    if data.get("media_type") == "image":
        img_url = data.get("url")

        img_name = f"apod_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        img_path = IMG_DIR / img_name

        img_data = requests.get(img_url).content
        with open(img_path, "wb") as f:
            f.write(img_data)

        print(f"Downloaded APOD image to: {img_path}")

    return data

if __name__ == "__main__":
    extract_nasa_apod()