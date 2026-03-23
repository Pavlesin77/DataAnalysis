from .database import get_connection


class DailyReportsInsert:
    def insert_daily_reports(self, date, df_revenue, df_transactions, df_average):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            for city in df_revenue.index:
                cursor.execute("""
                INSERT INTO daily_reports (
                    date,
                    city,
                    total_revenue,
                    number_of_transactions,
                    average_transaction
                )
                VALUES (%s, %s, %s, %s, %s)
            """, (
                    date,
                    city,
                    float(df_revenue.loc[city, 'Total']),
                    int(df_transactions.loc[city, 'Total']),
                    float(df_average.loc[city, 'Total'])
                ))

            connection.commit()
            print(f"Daily report for {date} inserted into database!")

        except Exception as e:
            connection.rollback()
            print(f"Error — rollback: {e}")
            raise

        finally:
            cursor.close()
            connection.close()


class DailyProductReportsInsert:

    def insert_daily_product_reports(self, date, df):
        connection = get_connection()
        cursor = connection.cursor()

        try:
            for _, row in df.iterrows():
                cursor.execute("""
                    INSERT INTO daily_product_reports (
                        date,
                        city,
                        product,
                        revenue,
                        transactions,
                        average
                    )
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (
                    date,
                    row['City'],
                    row['Product'],
                    float(row['Revenue']),
                    int(row['Transactions']),
                    float(row['Average'])
                ))

            connection.commit()
            print(f"Product report for {date} inserted into database!")

        except Exception as e:
            connection.rollback()
            print(f"Error — rollback: {e}")
            raise

        finally:
            cursor.close()
            connection.close()
