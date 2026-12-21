
from pyspark.sql import DataFrame

from src.utils.logger import setup_logger

logger = setup_logger("pyspark_engine")


def process_with_pyspark(data, operation="copy", **kwargs):
    """
    Process data using the PySpark engine.
    """

    try:
        if not isinstance(data, DataFrame):
            raise TypeError("Input must be a PySpark DataFrame.")

        logger.info(
            f"Starting PySpark processing: {operation}"
        )

        if operation == "copy":
            # Spark DataFrames are immutable, so return the same DataFrame.
            result = data

        elif operation == "sort":
            columns = kwargs["columns"]
            ascending = kwargs.get("ascending", True)

            if isinstance(columns, str):
                columns = [columns]

            if ascending:
                result = data.orderBy(*columns)
            else:
                result = data.orderBy(
                    *[data[column].desc() for column in columns]
                )

        elif operation == "select":
            columns = kwargs["columns"]
            result = data.select(*columns)

        elif operation == "describe":
            result = data.describe()

        elif operation == "count":
            result = data.count()

        else:
            raise ValueError(
                f"Unsupported PySpark operation: {operation}"
            )

        logger.info("PySpark processing completed.")

        return result

    except Exception:
        logger.exception("PySpark processing failed.")
        raise
