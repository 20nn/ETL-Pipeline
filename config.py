from pathlib import Path

API_KEY: str = "2URIYVEJDA90MZHL"
API_URL: str = "https://www.alphavantage.co/query"

SYMBOLS: list[str] = ["AAPL", "GOOG", "MSFT"]

RAW_DATA_DIR: Path = Path("raw_data")
DATABASE_PATH: Path = Path("stock_data.db")

API_OUTPUT_SIZE: str = "compact"
API_FUNCTION: str = "TIME_SERIES_DAILY"
