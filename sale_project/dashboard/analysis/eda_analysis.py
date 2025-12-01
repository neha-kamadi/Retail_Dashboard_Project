import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
from django.conf import settings
def perform_eda():
    data_path = os.path.join(settings.BASE_DIR,'dashboard','analysis','data','salesdata.csv')
    df = pd.read_csv( data_path , encoding='Windows-1252',)
    print("data load succesfully") 
    os.makedirs(os.path.join('dashboard', 'static', 'dashboard', 'charts'), exist_ok=True)
    charts_dir = os.path.join('dashboard', 'static', 'dashboard', 'charts')

    # Clean data
    df.drop_duplicates(inplace=True)
    df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
    df.fillna({'Sales': df['Sales'].median(), 'Profit': df['Profit'].median()}, inplace=True)

    # ⿡ Sales by Region
    plt.figure(figsize=(6,4))
    sns.barplot(data=df, x='Region', y='Sales', estimator='sum', ci=None)
    plt.title('Sales by Region')
    plt.tight_layout()
    plt.savefig(os.path.join(charts_dir, 'sales_by_region.png'))
    plt.close()

    # ⿢ Sales by Category
    plt.figure(figsize=(6,4))
    sns.barplot(data=df, x='Category', y='Sales', estimator='sum', ci=None)
    plt.title('Sales by Category')
    plt.tight_layout()
    plt.savefig(os.path.join(charts_dir, 'sales_by_category.png'))
    plt.close()

    # ⿣ Monthly Sales Trend
    df['Month'] = df['Order Date'].dt.to_period('M').astype(str)
    monthly = df.groupby('Month')['Sales'].sum().reset_index()
    plt.figure(figsize=(8,4))
    sns.lineplot(data=monthly, x='Month', y='Sales', marker='o')
    plt.title('Monthly Sales Trend')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(charts_dir, 'monthly_sales_trend.png'))
    plt.close()

    return ['sales_by_region.png', 'sales_by_category.png', 'monthly_sales_trend.png']

