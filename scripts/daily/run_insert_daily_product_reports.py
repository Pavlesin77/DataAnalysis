import argparse
from datetime import datetime
import os
import sys
import logging

import pandas as pd

from src import DailyProductReportsInsert

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    encoding='utf-8',
    format="%(asctime)s — %(levelname)s — %(message)s"
)


def main():
    parser = argparse.ArgumentParser(description="Inserts daily product report into database")
    parser.add_argument("--date", type=str, required=True, help="Date in YYYY-MM-DD format")
    args = parser.parse_args()

    date = args.date

    logging.info("Script started: run_insert_daily_product_reports.py")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        logging.error(f"Invalid date format: {date}")
        sys.exit(1)

    files = {
        'products': f'reports/csv/daily/product_analysis_by_city_{date}.csv',
    }

    for name, path in files.items():
        if not os.path.exists(path):
            logging.error(f"File not found: {path}")
            sys.exit(1)
        logging.info(f"File found: {path}")

    try:
        df_products = pd.read_csv(files['products'], encoding='utf-8')
        logging.info("CSV files loaded")
    except Exception as e:
        logging.error(f"Error loading CSV files: {e}")
        sys.exit(1)

    logging.info("Inserting data into database...")
    try:
        DailyProductReportsInsert().insert_daily_product_reports(
            date,
            df_products
        )
        logging.info("Data inserted into database")
    except Exception as e:
        logging.error(f"Error inserting into database: {e}")
        sys.exit(1)

    logging.info("Script finished")


if __name__ == "__main__":
    main()
