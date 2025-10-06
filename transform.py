"""Transform raw stock data into clean format."""

import json
import pandas as pd
from datetime import datetime
from typing import Optional, List
from pydantic import ValidationError

from models import StockData


def transform_stock_data(json_file: str, symbol: str) -> Optional[pd.DataFrame]:
    print(f"[TRANSFORM] Processing {json_file}...")

    try:
        with open(json_file, 'r') as f:
            data = json.load(f)

        time_series = data.get("Time Series (Daily)", {})

        if not time_series:
            print("[ERROR] No time series data found")
            return None

        records: List[dict] = []
        extraction_time = datetime.now()

        for date_str, values in time_series.items():
            try:
                open_price = float(values["1. open"])
                high_price = float(values["2. high"])
                low_price = float(values["3. low"])
                close_price = float(values["4. close"])
                volume = int(values["5. volume"])

                daily_change = ((close_price - open_price) / open_price) * 100

                stock_data = StockData(
                    symbol=symbol,
                    date=date_str,
                    open=open_price,
                    high=high_price,
                    low=low_price,
                    close=close_price,
                    volume=volume,
                    daily_change_percentage=round(daily_change, 2),
                    extraction_timestamp=extraction_time
                )

                records.append(stock_data.model_dump())

            except ValidationError as e:
                print(f"[WARNING] Validation failed for {date_str}: {e}")
                continue
            except Exception as e:
                print(f"[WARNING] Error processing {date_str}: {e}")
                continue

        df = pd.DataFrame(records)

        print(f"[TRANSFORM] Transformed {len(df)} records for {symbol}")
        return df

    except Exception as e:
        print(f"[ERROR] Failed to transform: {e}")
        return None