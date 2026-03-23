import matplotlib.pyplot as plt


# Annual/monthly/weekly charts
def chart_revenue_by_product(df_revenue, month=None, week=None, save=True):
    if month:
        suffix = f'_{month}'
        folder = 'monthly'
    elif week:
        suffix = f'_{week}'
        folder = 'weekly'
    else:
        suffix = ''
        folder = 'annual'
    df_revenue.sort_values().plot(kind='bar', figsize=(10, 6))
    plt.title('Revenue by product')
    plt.xlabel('Product')
    plt.ylabel('Revenue (RSD)')
    plt.tight_layout()
    if save:
        plt.savefig(f'../reports/graphs/{folder}/chart_revenue_by_product{suffix}.png')
    plt.show()


def chart_transactions_by_city(df_transactions, month=None, week=None, save=True):
    if month:
        suffix = f'_{month}'
        folder = 'monthly'
    elif week:
        suffix = f'_{week}'
        folder = 'weekly'
    else:
        suffix = ''
        folder = 'annual'
    df_transactions.sort_values().plot(kind='bar', figsize=(10, 6))
    plt.title('Number of transactions by city')
    plt.xlabel('City')
    plt.ylabel('Number of transactions')
    plt.tight_layout()
    if save:
        plt.savefig(f'../reports/graphs/{folder}/chart_transactions_by_city{suffix}.png')
    plt.show()


def chart_average_by_month(df_average, month=None, week=None, save=True):
    if month:
        suffix = f'_{month}'
        folder = 'monthly'
    elif week:
        suffix = f'_{week}'
        folder = 'weekly'
    else:
        suffix = ''
        folder = 'annual'
    df_average.sort_index().plot(kind='line', figsize=(10, 6))
    plt.title('Average transaction value by month')
    plt.xlabel('Month')
    plt.ylabel('Average (RSD)')
    plt.xticks(range(1, 13))
    plt.tight_layout()
    if save:
        plt.savefig(f'../reports/graphs/{folder}/chart_average_by_month{suffix}.png')
    plt.show()


def chart_revenue_by_product_and_city(df_revenue_city, month=None, week=None, save=True):
    if month:
        suffix = f'_{month}'
        folder = 'monthly'
    elif week:
        suffix = f'_{week}'
        folder = 'weekly'
    else:
        suffix = ''
        folder = 'annual'
    df_revenue_city.plot(kind='bar', figsize=(10, 6))
    plt.title('Revenue by product and city')
    plt.xlabel('Product')
    plt.ylabel('Revenue (RSD)')
    plt.tight_layout()
    if save:
        plt.savefig(f'../reports/graphs/{folder}/chart_revenue_by_product_and_city{suffix}.png')
    plt.show()


def chart_revenue_by_day(df_revenue_day, month=None, week=None, save=True):
    if month:
        suffix = f'_{month}'
        folder = 'monthly'
    elif week:
        suffix = f'_{week}'
        folder = 'weekly'
    else:
        suffix = ''
        folder = 'annual'
    df_revenue_day.sort_values().plot(kind='bar', figsize=(10, 6))
    plt.title('Revenue by day of the week')
    plt.xlabel('Day')
    plt.ylabel('Revenue (RSD)')
    plt.tight_layout()
    if save:
        plt.savefig(f'../reports/graphs/{folder}/chart_revenue_by_day{suffix}.png')
    plt.show()


def chart_transactions_by_day(df_transactions_day, month=None, week=None, save=True):
    if month:
        suffix = f'_{month}'
        folder = 'monthly'
    elif week:
        suffix = f'_{week}'
        folder = 'weekly'
    else:
        suffix = ''
        folder = 'annual'
    df_transactions_day.sort_values().plot(kind='bar', figsize=(10, 6))
    plt.title('Number of transactions by day of the week')
    plt.xlabel('Day')
    plt.ylabel('Number of transactions')
    plt.tight_layout()
    if save:
        plt.savefig(f'../reports/graphs/{folder}/chart_transactions_by_day{suffix}.png')
    plt.show()


def chart_average_by_day(df_average_day, month=None, week=None, save=True):
    if month:
        suffix = f'_{month}'
        folder = 'monthly'
    elif week:
        suffix = f'_{week}'
        folder = 'weekly'
    else:
        suffix = ''
        folder = 'annual'
    df_average_day.sort_values().plot(kind='bar', figsize=(10, 6))
    plt.title('Average transaction value by day of the week')
    plt.xlabel('Day')
    plt.ylabel('Average (RSD)')
    plt.tight_layout()
    if save:
        plt.savefig(f'../reports/graphs/{folder}/chart_average_by_day{suffix}.png')
    plt.show()


# Monthly charts
def chart_revenue_by_day_of_month(df_revenue_day_month, month, save=True):
    df_revenue_day_month.sort_index().plot(kind='bar', figsize=(10, 6))
    plt.title('Revenue by day of the month')
    plt.xlabel('Day')
    plt.ylabel('Revenue (RSD)')
    plt.tight_layout()
    if save:
        plt.savefig(f'../reports/graphs/monthly/chart_revenue_by_day_of_month_{month}.png')
    plt.show()


def chart_transactions_by_day_of_month(df_transactions_day_month, month, save=True):
    df_transactions_day_month.sort_index().plot(kind='bar', figsize=(10, 6))
    plt.title('Number of transactions by day of the month')
    plt.xlabel('Day')
    plt.ylabel('Number of transactions')
    plt.tight_layout()
    if save:
        plt.savefig(f'../reports/graphs/monthly/chart_transactions_by_day_of_month_{month}.png')
    plt.show()


def chart_average_by_day_of_month(df_average_day_month, month, save=True):
    df_average_day_month.sort_index().plot(kind='bar', figsize=(10, 6))
    plt.title('Average transaction value by day of the month')
    plt.xlabel('Day')
    plt.ylabel('Average (RSD)')
    plt.tight_layout()
    if save:
        plt.savefig(f'../reports/graphs/monthly/chart_average_by_day_of_month_{month}.png')
    plt.show()
