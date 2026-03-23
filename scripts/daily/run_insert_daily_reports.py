import argparse
import os
import sys
from datetime import datetime
import logging

import pandas as pd

from src import DailyReportsInsert
from src.constants import CITY_COLUMN

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    encoding='utf-8',
    format="%(asctime)s — %(levelname)s — %(message)s"
)


def main():
    parser = argparse.ArgumentParser(description="Inserts daily report into database")
    parser.add_argument("--date", type=str, required=True, help="Date in YYYY-MM-DD format")
    args = parser.parse_args()

    date = args.date

    logging.info("Script started: run_insert_daily_reports.py")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        logging.error(f"Invalid date format: {date}")
        sys.exit(1)

    files = {
        'revenue': f'reports/csv/daily/revenue_by_city_{date}.csv',
        'transactions': f'reports/csv/daily/transactions_by_city_{date}.csv',
        'average': f'reports/csv/daily/average_by_city_{date}.csv',
    }

    for name, path in files.items():
        if not os.path.exists(path):
            logging.error(f"File not found: {path}")
            sys.exit(1)
        logging.info(f"File found: {path}")

    try:
        df_revenue = pd.read_csv(files['revenue'], index_col=CITY_COLUMN, encoding='utf-8')
        df_transactions = pd.read_csv(files['transactions'], index_col=CITY_COLUMN, encoding='utf-8')
        df_average = pd.read_csv(files['average'], index_col=CITY_COLUMN, encoding='utf-8')
        logging.info("CSV files loaded")
    except Exception as e:
        logging.error(f"Error loading CSV files: {e}")
        sys.exit(1)

    logging.info("Inserting data into database...")
    try:
        DailyReportsInsert().insert_daily_reports(
            date,
            df_revenue,
            df_transactions,
            df_average
        )
        logging.info("Data inserted into database")
    except Exception as e:
        logging.error(f"Error inserting into database: {e}")
        sys.exit(1)

    logging.info("Script finished")


if __name__ == "__main__":
    main()
