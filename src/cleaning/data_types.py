
import pandas as pd

from src.utils.logger import setup_logger

logger = setup_logger("data_type")


def standardize_data_types(data):
    """
    Standardize common data types in a DataFrame.
    """

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        cleaned_data = data.copy()

        logger.info("Starting data type standardization.")

        # Remove extra spaces from column names
        cleaned_data.columns = [
            str(column).strip().lower().replace(" ", "_")
            for column in cleaned_data.columns
        ]

        # Convert object columns containing numeric values
        for column in cleaned_data.columns:

            if cleaned_data[column].dtype == "object":

                converted = pd.to_numeric(
                    cleaned_data[column],
                    errors="coerce"
                )

                # Convert only if all non-empty values are numeric
                if converted.notna().sum() == cleaned_data[column].notna().sum():
                    cleaned_data[column] = converted

        logger.info("Data type standardization completed.")

        return cleaned_data

    except Exception:
        logger.exception("Data type standardization failed.")
        raise
