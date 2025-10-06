import requests
import json
from datetime import datetime
from pathlib import Path
from typing import Optional

from config import API_KEY, API_URL, RAW_DATA_DIR


def extract_stock_data(symbol: str) -> Optional[str]:
    print(f"[EXTRACT] Fetching data for {symbol}...")

    Path(RAW_DATA_DIR).mkdir(exist_ok=True)

    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "apikey": API_KEY,
        "outputsize": "compact"
    }

    try:
        response = requests.get(API_URL, params=params)
        response.raise_for_status()
        data = response.json()

        if "Error Message" in data:
            print(f"[ERROR] {data['Error Message']}")
            return None

        if "Note" in data:
            print(f"[WARNING] API rate limit: {data['Note']}")
            return None

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"{RAW_DATA_DIR}/{symbol}_{timestamp}.json"

        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)

        print(f"[EXTRACT] Saved to {filename}")
        return filename

    except Exception as e:
        print(f"[ERROR] Failed to extract {symbol}: {e}")
        return None