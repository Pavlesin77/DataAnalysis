from src.db_schema import (DailyReportsTable,
                           DailyProductReportsTable,
                           )


def test_create_tables():
    DailyReportsTable().create()
    DailyProductReportsTable().create()


if __name__ == "__main__":
    test_create_tables()
