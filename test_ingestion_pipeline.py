
from pipelines.ingestion_pipeline import run_ingestion

# Run CSV ingestion through the central pipeline
data = run_ingestion(
    source_type="csv",
    file_path="data/samples/ecommerce_test.csv"
)

print("\nCentral Ingestion Pipeline Successful!")

print("\nExtracted Data:")
print(data)

print("\nDataset Information:")
print("Rows:", len(data))
print("Columns:", len(data.columns))
print("Column Names:", list(data.columns))
