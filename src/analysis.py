# Annual/monthly/weekly data analysis
def revenue_by_product(df):
    return df.groupby('Product')['Total'].sum().sort_values(ascending=False)


def transactions_by_city(df):
    return df.groupby('City')['Total'].count().sort_values(ascending=False)


def revenue_by_city(df):
    return df.groupby('City')['Total'].sum().sort_values(ascending=False)


def average_by_city(df):
    return df.groupby('City')['Total'].mean().sort_values(ascending=False)


def average_by_month(df):
    return df.groupby('Month')['Total'].mean().sort_values(ascending=False)


def product_analysis(df):
    return df.groupby('Product')['Total'].agg(
        Revenue='sum',
        Transactions='count',
        Average='mean'
    )


def revenue_by_product_and_city(df):
    return df.groupby(['Product', 'City'])['Total'].sum().unstack()


def revenue_by_day(df):
    return df.groupby('DayOfWeek')['Total'].sum().sort_values(ascending=False)


def transactions_by_day(df):
    return df.groupby('DayOfWeek')['Total'].count().sort_values(ascending=False)


def average_by_day(df):
    return df.groupby('DayOfWeek')['Total'].mean().sort_values(ascending=False)


# Monthly data analysis
def revenue_by_day_of_month(df):
    return df.groupby(df['Date'].dt.day)['Total'].sum().sort_values(ascending=False)


def transactions_by_day_of_month(df):
    return df.groupby(df['Date'].dt.day)['Total'].count().sort_values(ascending=False)


def average_by_day_of_month(df):
    return df.groupby(df['Date'].dt.day)['Total'].mean().sort_values(ascending=False)


# Daily data analysis
def product_analysis_by_city(df):
    return df.groupby(['City', 'Product'])['Total'].agg(
        Revenue='sum',
        Transactions='count',
        Average='mean'
    )
