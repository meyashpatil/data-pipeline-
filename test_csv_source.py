
from src.ingestion.csv_source import ingest_csv

# CSV file location
file_path = "data/samples/ecommerce_test.csv"

# Ingest CSV data
data = ingest_csv(file_path)

# Display the data
print("\nIngested Data:")
print(data)

# Display dataset information
print("\nDataset Information:")
print("Total Rows:", len(data))
print("Total Columns:", len(data.columns))
print("Column Names:", list(data.columns))
