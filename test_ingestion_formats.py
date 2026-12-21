
from src.ingestion.file_detector import detect_file_format
from pipelines.ingestion_pipeline import run_ingestion

test_files = [
    "data/raw/Iris.csv",
    "data/samples/ecommerce_test.json",
    "data/samples/ecommerce_test.parquet"
]

print("\nAUTOMATIC INGESTION FORMAT TEST")
print("================================")

for file_path in test_files:

    print(f"\nTesting: {file_path}")

    try:
        detected_format = detect_file_format(file_path)

        data = run_ingestion(
            detected_format,
            file_path=file_path
        )

        print("Detected format:", detected_format)
        print("Rows:", len(data))
        print("Columns:", len(data.columns))
        print("Column names:", list(data.columns))
        print("STATUS: SUCCESS")

    except Exception as error:

        print("STATUS: FAILED")
        print("Error:", error)

print("\nINGESTION FORMAT TEST COMPLETED")
