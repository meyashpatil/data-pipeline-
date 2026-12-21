
from src.storage.csv_storage import read_csv
from src.storage.parquet_storage import read_parquet, write_parquet

# Read the CSV dataset created in the previous step
data = read_csv("data/samples/ecommerce_test.csv")

# Save the dataset in Parquet format
write_parquet(data, "data/samples/ecommerce_test.parquet")

# Read the saved Parquet dataset
loaded_data = read_parquet("data/samples/ecommerce_test.parquet")

print("\nLoaded Parquet Dataset:")
print(loaded_data)

print("\nDataset Information:")
print("Rows:", len(loaded_data))
print("Columns:", len(loaded_data.columns))

print("\nParquet Storage Test Completed!")
