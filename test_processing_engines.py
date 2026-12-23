
import pandas as pd

from pipelines.processing_pipeline import run_processing


data = pd.DataFrame({
    "Name": ["Amit", "Rahul", "Priya", "Sneha"],
    "Age": [25, 30, 28, 24],
    "Salary": [30000, 45000, 40000, 35000]
})


engines = ["pandas", "polars", "pyspark", "duckdb"]

operations = [
    {
        "name": "COPY",
        "operation": "copy",
        "kwargs": {}
    },
    {
        "name": "SORT",
        "operation": "sort",
        "kwargs": {
            "columns": ["Salary"],
            "ascending": False
        }
    },
    {
        "name": "SELECT",
        "operation": "select",
        "kwargs": {
            "columns": ["Name", "Salary"]
        }
    },
    {
        "name": "DESCRIBE",
        "operation": "describe",
        "kwargs": {}
    }
]


passed = 0
failed = 0


for engine in engines:

    print("\n" + "=" * 55)
    print(f"TESTING {engine.upper()} ENGINE")
    print("=" * 55)

    for test in operations:

        print(f"\nOperation: {test['name']}")

        try:
            result = run_processing(
                data,
                engine=engine,
                operation=test["operation"],
                **test["kwargs"]
            )

            if not isinstance(result, pd.DataFrame):
                raise TypeError(
                    "Expected a Pandas DataFrame result."
                )

            if test["operation"] == "copy":
                assert result.shape == data.shape

            elif test["operation"] == "sort":
                assert result["Salary"].tolist() == [
                    45000, 40000, 35000, 30000
                ]

            elif test["operation"] == "select":
                assert list(result.columns) == [
                    "Name", "Salary"
                ]

            elif test["operation"] == "describe":
                assert not result.empty

            print("SUCCESS")
            print(result)

            passed += 1

        except Exception as error:

            print("FAILED")
            print(error)

            failed += 1


print("\n" + "=" * 55)
print("FINAL TEST SUMMARY")
print("=" * 55)

print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Total:  {passed + failed}")
