import pandas as pd


def load_data():
    # df = pd.read_csv('../data/processed/sales_data_processed.csv')
    df = pd.read_csv('data/processed/sales_data_processed.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    return df


def load_raw_data():
    df = pd.read_csv('../data/raw/sales_data.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    return df


def data_summary(df):
    print(f"Number of rows and columns: {df.shape}")
    print(f"\nColumn types:")
    print(df.dtypes)
    print(f"\nStatistics:")
    print(df.describe(include='all'))