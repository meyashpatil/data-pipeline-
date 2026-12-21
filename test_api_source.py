
from src.ingestion.api_source import ingest_api

# Public API URL
api_url = "https://jsonplaceholder.typicode.com/posts"

# Ingest API data
data = ingest_api(api_url)

# Display first five records
print("\nAPI Ingested Data:")
print(data.head())

# Display dataset information
print("\nDataset Information:")
print("Total Rows:", len(data))
print("Total Columns:", len(data.columns))
print("Column Names:", list(data.columns))
