
import pandas as pd

from src.utils.logger import setup_logger

logger = setup_logger("pandas_engine")


def process_with_pandas(data, operation="copy", **kwargs):
    """
    Process data using the Pandas engine.
    """

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        logger.info(
            f"Starting Pandas processing: {operation}"
        )

        if operation == "copy":
            result = data.copy()

        elif operation == "sort":
            columns = kwargs["columns"]
            ascending = kwargs.get("ascending", True)

            result = data.sort_values(
                by=columns,
                ascending=ascending
            )

        elif operation == "select":
            columns = kwargs["columns"]

            result = data[columns].copy()

        elif operation == "describe":
            result = data.describe(include="all")

        else:
            raise ValueError(
                f"Unsupported Pandas operation: {operation}"
            )

        logger.info("Pandas processing completed.")

        return result

    except Exception:
        logger.exception("Pandas processing failed.")
        raise
