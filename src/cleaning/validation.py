
import pandas as pd

from src.utils.logger import setup_logger

logger = setup_logger("validation")


def validate_data(data):
    """
    Validate the quality of a DataFrame.
    """

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        logger.info("Starting data validation.")

        validation_results = {
            "is_valid": True,
            "row_count": len(data),
            "column_count": len(data.columns),
            "duplicate_count": int(data.duplicated().sum()),
            "missing_values": int(data.isnull().sum().sum()),
            "empty_columns": [],
            "issues": []
        }

        # Check for empty DataFrame
        if data.empty:
            validation_results["issues"].append(
                "DataFrame is empty."
            )

        # Check for empty columns
        empty_columns = data.columns[data.isnull().all()].tolist()

        validation_results["empty_columns"] = empty_columns

        if empty_columns:
            validation_results["issues"].append(
                "One or more columns contain only missing values."
            )

        # Check duplicate records
        if validation_results["duplicate_count"] > 0:
            validation_results["issues"].append(
                "Duplicate records found."
            )

        # Check missing values
        if validation_results["missing_values"] > 0:
            validation_results["issues"].append(
                "Missing values found."
            )

        validation_results["is_valid"] = (
            len(validation_results["issues"]) == 0
        )

        logger.info(
            f"Data validation completed. "
            f"Valid: {validation_results['is_valid']}"
        )

        return validation_results

    except Exception:
        logger.exception("Data validation failed.")
        raise
