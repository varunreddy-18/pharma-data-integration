import pandas as pd

def clean_data(df):
    print("Starting data cleaning...")

    # 1. Standardize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # 2. Remove duplicates
    df = df.drop_duplicates()

    # 3. Trim string columns
    str_cols = df.select_dtypes(include='object').columns
    for col in str_cols:
        df.loc[:, col] = df[col].str.strip()

    # 4. Handle missing values
    df = df.dropna(subset=['product_name', 'customer_name'])

    # 5. Fill numeric nulls
    df['quantity'] = df['quantity'].fillna(0)
    df['price'] = df['price'].fillna(0)
    df['sales'] = df['sales'].fillna(0)

    # 6. Convert data types
    df['quantity'] = df['quantity'].astype(int)
    df['price'] = df['price'].astype(float)
    df['sales'] = df['sales'].astype(float)

    print("Data cleaning completed.")
    return df