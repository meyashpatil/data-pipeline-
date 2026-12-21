
import polars as pl

from src.utils.logger import setup_logger

logger = setup_logger("polars_engine")


def process_with_polars(data, operation="copy", **kwargs):
    """
    Process data using the Polars engine.
    """

    try:
        if not isinstance(data, pl.DataFrame):
            raise TypeError("Input must be a Polars DataFrame.")

        logger.info(
            f"Starting Polars processing: {operation}"
        )

        if operation == "copy":
            result = data.clone()

        elif operation == "sort":
            columns = kwargs["columns"]
            descending = kwargs.get("descending", False)

            result = data.sort(
                by=columns,
                descending=descending
            )

        elif operation == "select":
            columns = kwargs["columns"]

            result = data.select(columns)

        elif operation == "describe":
            result = data.describe()

        else:
            raise ValueError(
                f"Unsupported Polars operation: {operation}"
            )

        logger.info("Polars processing completed.")

        return result

    except Exception:
        logger.exception("Polars processing failed.")
        raise
