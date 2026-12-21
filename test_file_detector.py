
from src.ingestion.file_detector import detect_file_format

test_files = [
    "data/raw/Iris.csv",
    "data/samples/ecommerce_test.json",
    "data/samples/ecommerce_test.parquet"
]

print("\nFILE FORMAT DETECTION TEST")
print("--------------------------")

for file_path in test_files:
    detected_format = detect_file_format(file_path)

    print(f"File: {file_path}")
    print(f"Detected format: {detected_format}")
    print("--------------------------")

print("File detection test completed!")
