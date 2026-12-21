
import pandas as pd

from src.utils.logger import setup_logger

logger = setup_logger("duplicates")


def remove_duplicates(data):
    """
    Remove duplicate records from a DataFrame.
    """

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        cleaned_data = data.copy()

        original_count = len(cleaned_data)

        logger.info("Starting duplicate removal.")

        # Remove duplicate rows
        cleaned_data.drop_duplicates(inplace=True)

        removed_count = original_count - len(cleaned_data)

        logger.info(
            f"Duplicate removal completed. "
            f"Rows removed: {removed_count}"
        )

        return cleaned_data

    except Exception:
        logger.exception("Duplicate removal failed.")
        raise
