from .database import get_connection


class DailyReportsTable:

    def create(self):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS daily_reports (
                id SERIAL PRIMARY KEY,
                date DATE NOT NULL,
                city VARCHAR(100) NOT NULL,
                total_revenue NUMERIC(10, 2),
                number_of_transactions INTEGER,
                average_transaction NUMERIC(10, 2),
                UNIQUE (date, city)
            )
        """)
        connection.commit()
        cursor.close()
        connection.close()
        print("Table daily_reports created!")


class DailyProductReportsTable:

    def create(self):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS daily_product_reports (
                id SERIAL PRIMARY KEY,
                date DATE NOT NULL,
                city VARCHAR(100) NOT NULL,
                product VARCHAR(200) NOT NULL,
                revenue NUMERIC(10, 2),
                transactions INTEGER,
                average NUMERIC(10, 2),
                UNIQUE (date, city, product)
            )
        """)
        connection.commit()
        cursor.close()
        connection.close()
        print("Table daily_product_reports created!")