import sqlite3
import pandas as pd
from typing import Tuple

from config import DATABASE_PATH


def create_table() -> None:
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock_daily_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT NOT NULL,
            date DATE NOT NULL,
            open_price REAL NOT NULL,
            high_price REAL NOT NULL,
            low_price REAL NOT NULL,
            close_price REAL NOT NULL,
            volume INTEGER NOT NULL,
            daily_change_percentage REAL,
            extraction_timestamp TIMESTAMP NOT NULL,
            UNIQUE(symbol, date)
        )
    """)

    conn.commit()
    conn.close()
    print("[LOAD] Table ready")


def load_to_database(df: pd.DataFrame) -> Tuple[int, int]:
    if df is None or df.empty:
        print("[LOAD] No data to load")
        return (0, 0)

    print(f"[LOAD] Loading {len(df)} records...")

    conn = sqlite3.connect(DATABASE_PATH)
    inserted = 0
    skipped = 0

    for _, row in df.iterrows():
        try:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO stock_daily_data 
                (symbol, date, open_price, high_price, low_price, 
                 close_price, volume, daily_change_percentage, extraction_timestamp)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                row['symbol'],
                row['date'].strftime('%Y-%m-%d'),
                row['open'],
                row['high'],
                row['low'],
                row['close'],
                int(row['volume']),
                row['daily_change_percentage'],
                row['extraction_timestamp'].strftime('%Y-%m-%d %H:%M:%S')
            ))
            inserted += 1
        except sqlite3.IntegrityError:
            skipped += 1

    conn.commit()
    conn.close()

    print(f"[LOAD] Inserted {inserted} records (skipped {skipped} duplicates)")
    return (inserted, skipped)


def get_latest_data(limit: int = 15) -> pd.DataFrame:
    conn = sqlite3.connect(DATABASE_PATH)

    query = """
        SELECT symbol, date, close_price, daily_change_percentage
        FROM stock_daily_data
        ORDER BY date DESC, symbol
        LIMIT ?
    """

    df = pd.read_sql_query(query, conn, params=(limit,))
    conn.close()

    return df