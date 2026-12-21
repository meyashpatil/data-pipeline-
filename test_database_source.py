
from src.ingestion.database_source import ingest_database

# Existing DuckDB database
db_path = "data/samples/ecommerce.duckdb"

# SQL query to extract all records
query = "SELECT * FROM ecommerce_orders"

# Perform database ingestion
data = ingest_database(db_path, query)

print("\nDatabase Ingestion Successful!")

print("\nExtracted Data:")
print(data)

print("\nDataset Information:")
print("Total Rows:", len(data))
print("Total Columns:", len(data.columns))
print("Column Names:", list(data.columns))
