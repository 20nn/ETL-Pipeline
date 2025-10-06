import schedule
import time
from datetime import datetime

from main import run_etl


def scheduled_job() -> None:
    print(f"\n{'=' * 60}")
    print(f"Scheduled Run - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print('=' * 60)

    try:
        run_etl()
        print(f"\n✓ Completed at {datetime.now().strftime('%H:%M:%S')}\n")
    except Exception as e:
        print(f"\n✗ Failed: {e}\n")


if __name__ == "__main__":
    schedule.every().day.at("18:00").do(scheduled_job)

    print("=" * 60)
    print("ETL Scheduler Started")
    print("=" * 60)
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("Scheduled: Daily at 18:00 (6 PM)")
    print("Press Ctrl+C to stop")
    print("=" * 60)

    print("\nRunning initial job...")
    scheduled_job()

    while True:
        schedule.run_pending()
        time.sleep(60)