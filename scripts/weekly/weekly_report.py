import argparse
import logging

from src.data_loader import load_data
from src.analysis import (
    revenue_by_city,
    transactions_by_city,
    average_by_city,
    product_analysis,
    revenue_by_day,
    transactions_by_day,
    average_by_day
)
from src.database import get_engine

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    encoding='utf-8',
    format="%(asctime)s — %(levelname)s — %(message)s"
)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--week', type=int, required=True, help='Week number (1-52)')
    args = parser.parse_args()
    logging.info(f"Script started: weekly_report.py for week {args.week}")

    df = load_data()
    df_week = df[df['Week'] == args.week]
    logging.info(f"Data loaded, number of transactions for week {args.week}: {df_week.shape[0]}")

    # weekly_city_reports
    df_revenue_city = revenue_by_city(df_week)
    df_transactions_city = transactions_by_city(df_week)
    df_average_city = average_by_city(df_week)

    df_city = df_revenue_city.to_frame('total_revenue') \
        .merge(df_transactions_city.to_frame('number_of_transactions'), on='City') \
        .merge(df_average_city.to_frame('average_transaction'), on='City').reset_index()
    df_city['average_transaction'] = df_city['average_transaction'].round(2)
    df_city['week'] = args.week
    logging.info("Aggregation for weekly_city_reports completed")

    # weekly_product_reports
    df_analysis = product_analysis(df_week).reset_index()
    df_analysis['Average'] = df_analysis['Average'].round(2)
    df_analysis['week'] = args.week
    logging.info("Aggregation for weekly_product_reports completed")

    # weekly_day_reports
    df_revenue_day = revenue_by_day(df_week)
    df_transactions_day = transactions_by_day(df_week)
    df_average_day = average_by_day(df_week)

    df_day = df_revenue_day.to_frame('total_revenue') \
        .merge(df_transactions_day.to_frame('number_of_transactions'), on='DayOfWeek') \
        .merge(df_average_day.to_frame('average_transaction'), on='DayOfWeek').reset_index()
    df_day['average_transaction'] = df_day['average_transaction'].round(2)
    df_day['week'] = args.week
    logging.info("Aggregation for weekly_day_reports completed")

    # insert into database
    engine = get_engine()
    logging.info("Inserting data into database...")

    df_city.to_sql('weekly_city_reports', con=engine, if_exists='append', index=False)
    logging.info("weekly_city_reports inserted into database")

    df_analysis.to_sql('weekly_product_reports', con=engine, if_exists='append', index=False)
    logging.info("weekly_product_reports inserted into database")

    df_day.to_sql('weekly_day_reports', con=engine, if_exists='append', index=False)
    logging.info("weekly_day_reports inserted into database")

    logging.info("Script finished")


if __name__ == '__main__':
    main()
