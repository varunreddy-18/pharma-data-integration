import pandas as pd

def transform_data(df):
    """
    Transform raw data into normalized dimension and fact tables for MySQL.
    
    Args:
        df: Raw DataFrame from data loading
    
    Returns:
        Dictionary containing normalized tables ready for database insertion
    """
    print("Starting data transformation...")

    # Avoid SettingWithCopy warnings by creating explicit copies
    df = df.copy()

    # ===============================================
    # STEP 1: Create Dimension Tables
    # ===============================================

    # Medicines - Extract unique products
    medicines_df = df[['product_name', 'product_class']].drop_duplicates().reset_index(drop=True)
    medicines_df['medicine_id'] = medicines_df.index + 1

    # Customers - Extract unique customer locations
    customers_df = df[['customer_name', 'city', 'country', 'latitude', 'longitude']].drop_duplicates().reset_index(drop=True)
    customers_df['customer_id'] = customers_df.index + 1

    # Distributors - Extract unique distributors and rename column
    distributors_df = df[['distributor']].drop_duplicates().reset_index(drop=True)
    distributors_df['distributor_id'] = distributors_df.index + 1
    distributors_df.rename(columns={'distributor': 'distributor_name'}, inplace=True)

    # Sales Teams - Extract unique sales representatives and rename column
    sales_team_df = df[['name_of_sales_rep', 'manager', 'sales_team']].drop_duplicates().reset_index(drop=True)
    sales_team_df['team_id'] = sales_team_df.index + 1
    sales_team_df.rename(columns={'name_of_sales_rep': 'sales_rep'}, inplace=True)

    # ===============================================
    # STEP 2: Create Date Column
    # ===============================================
    df['sale_date'] = pd.to_datetime(
    df['month'] + " " + df['year'].astype(str),
    format="%B %Y",
    errors='coerce'
    )

    # ===============================================
    # STEP 3: Merge Dimension IDs Back into Main DataFrame
    # ===============================================

    # Merge medicines IDs
    df = df.merge(
        medicines_df[['product_name', 'product_class', 'medicine_id']],
        on=['product_name', 'product_class'],
        how='left'
    )

    # Merge customer IDs
    df = df.merge(
        customers_df[['customer_name', 'city', 'country', 'latitude', 'longitude', 'customer_id']],
        on=['customer_name', 'city', 'country', 'latitude', 'longitude'],
        how='left'
    )

    # Merge distributor IDs (join on renamed column)
    df = df.merge(
        distributors_df[['distributor_name', 'distributor_id']],
        left_on='distributor',
        right_on='distributor_name',
        how='left'
    )

    # Merge sales team IDs (join on renamed column)
    df = df.merge(
        sales_team_df[['sales_rep', 'manager', 'sales_team', 'team_id']],
        left_on=['name_of_sales_rep', 'manager', 'sales_team'],
        right_on=['sales_rep', 'manager', 'sales_team'],
        how='left'
    )

    # ===============================================
    # STEP 4: Create Sales Fact Table
    # ===============================================

    # Select columns for sales table BEFORE renaming
    sales_df = df[[
        'medicine_id',
        'customer_id',
        'distributor_id',
        'team_id',
        'quantity',
        'price',
        'sales',
        'sale_date',
        'channel',
        'sub-channel'
    ]].copy()

    # Rename columns to match MySQL schema
    sales_df.rename(columns={
        'sales': 'total_sales',
        'sub-channel': 'sub_channel'
    }, inplace=True)

    print("Transformation completed.")

    # ===============================================
    # STEP 5: Return All Tables
    # ===============================================
    return {
        "medicines": medicines_df,
        "customers": customers_df,
        "distributors": distributors_df,
        "sales_teams": sales_team_df,
        "sales": sales_df
    }