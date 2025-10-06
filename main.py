from config import SYMBOLS, API_KEY
from extract import extract_stock_data
from transform import transform_stock_data
from load import create_table, load_to_database, get_latest_data


def run_etl() -> None:
    print("=" * 60)
    print("Starting ETL Pipeline")
    print("=" * 60)

    if API_KEY is None:
        print("[ERROR] Please set your API key in config.py")
        print("Get it from: https://www.alphavantage.co/support/#api-key")
        return

    create_table()

    total_inserted = 0
    total_skipped = 0

    for symbol in SYMBOLS:
        print(f"\n--- Processing {symbol} ---")

        json_file = extract_stock_data(symbol)
        if not json_file:
            continue

        df = transform_stock_data(json_file, symbol)
        if df is None:
            continue

        inserted, skipped = load_to_database(df)
        total_inserted += inserted
        total_skipped += skipped

    print("\n" + "=" * 60)
    print("ETL Pipeline Completed")
    print("=" * 60)
    print(f"Total inserted: {total_inserted}")
    print(f"Total skipped: {total_skipped}")
    print("=" * 60)

    print("\n=== Latest Data ===")
    df = get_latest_data()
    if not df.empty:
        print(df.to_string(index=False))
    else:
        print("No data in database")


if __name__ == "__main__":
    run_etl()