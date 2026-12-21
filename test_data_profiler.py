
from src.analysis.data_profiler import profile_data
from src.ingestion.csv_source import ingest_csv
from src.ingestion.json_source import ingest_json


def test_iris_profiling():
    data = ingest_csv("data/raw/Iris.csv")
    profile = profile_data(data)

    print("\n===== IRIS DATASET PROFILE =====")
    print("Rows:", profile["row_count"])
    print("Columns:", profile["column_count"])
    print("Detected columns:", profile["columns"])


def test_ecommerce_profiling():
    data = ingest_json("data/samples/ecommerce_test.json")
    profile = profile_data(data)

    print("\n===== ECOMMERCE DATASET PROFILE =====")
    print("Rows:", profile["row_count"])
    print("Columns:", profile["column_count"])
    print("Detected columns:", profile["columns"])


if __name__ == "__main__":
    test_iris_profiling()
    test_ecommerce_profiling()

    print("\nBoth dataset profiling tests completed!")
