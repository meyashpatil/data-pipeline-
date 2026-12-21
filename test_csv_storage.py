
import pandas as pd

from src.storage.csv_storage import read_csv, write_csv


# Create sample dataset
data = pd.DataFrame({
    "Order_ID": [101, 102, 103],
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Price": [50000, 20000, 15000],
    "City": ["Pune", "Mumbai", "Kolhapur"]
})


# Write CSV file
write_csv(data, "data/samples/ecommerce_test.csv")


# Read CSV file
loaded_data = read_csv("data/samples/ecommerce_test.csv")


# Display results
print("\nLoaded Dataset:")
print(loaded_data)

print("\nDataset Information:")
print("Rows:", len(loaded_data))
print("Columns:", len(loaded_data.columns))

print("\nCSV Storage Test Completed!")
