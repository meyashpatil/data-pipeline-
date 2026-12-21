
from src.storage.csv_storage import read_csv
from src.storage.database_storage import (
    write_to_database,
    read_from_database
)

# Read the existing CSV dataset
data = read_csv("data/samples/ecommerce_test.csv")

# Store the dataset in DuckDB
write_to_database(
    data,
    "ecommerce_orders",
    "data/samples/ecommerce.duckdb"
)

# Read the database table
loaded_data = read_from_database(
    "ecommerce_orders",
    "data/samples/ecommerce.duckdb"
)

print("\nLoaded Database Dataset:")
print(loaded_data)

print("\nDataset Information:")
print("Rows:", len(loaded_data))
print("Columns:", len(loaded_data.columns))

print("\nDatabase Storage Test Completed!")
