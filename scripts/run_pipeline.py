import sys
from pathlib import Path

# Add parent directory to path so we can import from app
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.ingestion.load_data import load_csv
from app.cleaning.clean_data import clean_data
from app.transformation.transform_data import transform_data
from app.database.db_operations import insert_dataframe

def run_pipeline():
    """Execute the complete data pipeline: load → clean → transform → insert."""
    
    # Step 1: Load data
    data_path = Path(__file__).parent.parent / "data" / "raw" / "pharma-data.csv"
    df = load_csv(str(data_path))
    if df is None:
        return
    
    # Step 2: Clean data
    df = clean_data(df)
    
    # Step 3: Transform data
    tables = transform_data(df)
    
    # Step 4: Insert into database
    insert_dataframe(tables["medicines"], "medicines")
    insert_dataframe(tables["customers"], "customers")
    insert_dataframe(tables["distributors"], "distributors")
    insert_dataframe(tables["sales_teams"], "sales_teams")
    insert_dataframe(tables["sales"], "sales")

if __name__ == "__main__":
    run_pipeline()