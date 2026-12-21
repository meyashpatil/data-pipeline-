
from src.ingestion.json_source import ingest_json

# JSON file location
file_path = "data/samples/ecommerce_test.json"

# Ingest JSON data
data = ingest_json(file_path)

# Display ingested data
print("\nIngested JSON Data:")
print(data)

# Display dataset information
print("\nDataset Information:")
print("Total Rows:", len(data))
print("Total Columns:", len(data.columns))
print("Column Names:", list(data.columns))
