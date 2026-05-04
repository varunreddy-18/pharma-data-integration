from app.config.db_config import get_connection

def insert_dataframe(df, table_name):
    """
    Insert or replace DataFrame rows into MySQL table using batch upsert for optimal performance.
    Uses REPLACE INTO to handle duplicate IDs (overwrites existing records).
    
    Args:
        df: pandas DataFrame to insert
        table_name: Target MySQL table name
    """
    conn = get_connection()
    cursor = conn.cursor()

    print(f"\n📥 Inserting into {table_name}...")

    columns = ", ".join(df.columns)
    placeholders = ", ".join(["%s"] * len(df.columns))
    # Use REPLACE INTO to handle duplicate IDs (overwrites old data)
    query = f"REPLACE INTO {table_name} ({columns}) VALUES ({placeholders})"

    # Convert DataFrame rows to list of tuples for batch insertion
    data = [tuple(row) for row in df.values]
    
    try:
        # Batch replace - dramatically faster than row-by-row
        cursor.executemany(query, data)
        conn.commit()
        print(f"✅ Inserted {len(data)} rows into {table_name}")
    except Exception as e:
        print(f"❌ Error inserting into {table_name}: {str(e)}")
        conn.rollback()
    finally:
        cursor.close()
        conn.close()