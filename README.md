# DataAnalysisJourney

A data analysis project for a store's business operations. Covers the complete cycle — from generating and processing raw data, through exploratory analysis (EDA), to four levels of reporting: daily, weekly, monthly, and annual.

## Project Structure
```
DataAnalysisJourney/
├── data/
│   ├── raw/                          # Raw data
│   └── processed/                    # Processed data
├── notebooks/
│   ├── data_generation.ipynb         # Data generation
│   ├── data_processing.ipynb         # Data processing
│   ├── data_analysis.ipynb           # Exploratory analysis (EDA)
│   ├── daily_report.ipynb            # Daily report
│   ├── weekly_report.ipynb           # Weekly report
│   ├── monthly_report.ipynb          # Monthly report
│   └── annual_report.ipynb           # Annual report
├── src/
│   ├── data_loader.py                # Data loading
│   ├── analysis.py                   # Analysis functions
│   ├── visualization.py              # Visualization functions
│   ├── database.py                   # Database connection (psycopg2 and SQLAlchemy)
│   ├── db_schema.py                  # Table creation (daily report)
│   └── db_insert.py                  # Data insertion into database (daily report)
├── scripts/
│   ├── daily/
│   │   ├── run_insert_daily_reports.py
│   │   └── run_insert_daily_product_reports.py
│   └── weekly/
│       └── weekly_report.py
├── tests/
│   └── test_db_schema.py
├── reports/
│   ├── csv/
│   │   ├── daily/
│   │   ├── annual/
│   │   ├── monthly/
│   │   └── weekly/
│   └── graphs/
│       ├── annual/
│       ├── monthly/
│       └── weekly/
├── requirements.txt
└── README.md
```

## Analyses

Analyses are organized by reporting level:

- **Daily** — revenue, transactions and average by city, with detailed breakdown of sales by product and city
- **Annual** — revenue, transactions and average by product, city, month and day of week
- **Monthly** — same analyses filtered by selected month, with additional analysis by day of month
- **Weekly** — same analyses filtered by selected week

## Two Approaches to Reporting

During the development of this project, two approaches were used that document the journey from exploratory to production code.

### Notebook Approach (Exploratory)

Jupyter notebooks were used for exploratory analysis and report generation. Analysis results were saved to CSV files and then inserted into a PostgreSQL database through separate Python scripts. This approach is typical for the research and EDA phase, but is not an industry practice for production code.

Install dependencies:
```bash
pip install -r requirements.txt
```

Start Jupyter Notebook:
```bash
jupyter notebook
```

Execution order:
1. `data_generation.ipynb`
2. `data_processing.ipynb`
3. `data_analysis.ipynb`
4. `daily_report.ipynb`
5. `annual_report.ipynb`
6. `monthly_report.ipynb`
7. `weekly_report.ipynb`

Create database tables:
```bash
python -m tests.test_db_schema
```

To insert the daily report into the database, after running `daily_report.ipynb`:
```bash
python -m scripts.daily.run_insert_daily_reports --date YYYY-MM-DD
python -m scripts.daily.run_insert_daily_product_reports --date YYYY-MM-DD
```

### Production Approach (Python Script)

The weekly report is implemented as a production Python script that directly performs analysis and inserts results into the database without CSV intermediaries, in line with industry ETL practice. It uses SQLAlchemy and `df.to_sql()` for direct insertion of Pandas DataFrames into PostgreSQL.

The script executes the complete ETL process in one step:
- **Extract** — loads processed data from a CSV file
- **Transform** — performs aggregations by city, product and day of week
- **Load** — writes results directly to PostgreSQL, automatically creating tables on first run

Install dependencies:
```bash
pip install -r requirements.txt
```

Run:
```bash
python -m scripts.weekly.weekly_report --week <week_number>
```

Tables are created automatically on the first run of the script.

## Technologies

- Python, Pandas, Matplotlib, Jupyter Notebook
- PostgreSQL, psycopg2, SQLAlchemy

## Database

The project uses a PostgreSQL database. Credentials are defined in a `.env` file:
```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=data_analysis_journey
DB_USER=your_user
DB_PASSWORD=your_password
```