
import pandas as pd

from src.utils.logger import setup_logger

logger = setup_logger("missing_values")


def handle_missing_values(data):
    """
    Handle missing values in a DataFrame.
    """

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        cleaned_data = data.copy()

        logger.info("Starting missing value handling.")

        # Count missing values before cleaning
        missing_before = cleaned_data.isnull().sum().sum()

        # Remove rows where every value is missing
        cleaned_data.dropna(how="all", inplace=True)

        # Fill missing numeric values with column median
        numeric_columns = cleaned_data.select_dtypes(
            include=["number"]
        ).columns

        for column in numeric_columns:
            if cleaned_data[column].isnull().any():
                median_value = cleaned_data[column].median()
                cleaned_data[column] = cleaned_data[column].fillna(
                    median_value
                )

        # Fill missing text values with "Unknown"
        text_columns = cleaned_data.select_dtypes(
            include=["object", "string"]
        ).columns

        for column in text_columns:
            cleaned_data[column] = cleaned_data[column].fillna("Unknown")

        missing_after = cleaned_data.isnull().sum().sum()

        logger.info(
            f"Missing value handling completed. "
            f"Before: {missing_before}, After: {missing_after}"
        )

        return cleaned_data

    except Exception:
        logger.exception("Missing value handling failed.")
        raise
