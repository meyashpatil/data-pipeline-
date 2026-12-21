
import pandas as pd

from src.utils.logger import setup_logger

logger = setup_logger("feature_engineering")


def create_feature(data, new_column, source_columns, operation):
    """
    Create a new feature (column) using existing columns.
    """

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        # Check whether source columns exist
        for column in source_columns:
            if column not in data.columns:
                raise ValueError(
                    f"Column '{column}' does not exist."
                )

        if new_column in data.columns:
            raise ValueError(
                f"Column '{new_column}' already exists."
            )

        result = data.copy()

        logger.info(
            f"Creating feature '{new_column}' using {operation}."
        )

        if operation == "add":
            result[new_column] = (
                result[source_columns[0]] +
                result[source_columns[1]]
            )

        elif operation == "subtract":
            result[new_column] = (
                result[source_columns[0]] -
                result[source_columns[1]]
            )

        elif operation == "multiply":
            result[new_column] = (
                result[source_columns[0]] *
                result[source_columns[1]]
            )

        elif operation == "divide":
            if (result[source_columns[1]] == 0).any():
                raise ZeroDivisionError(
                    "Cannot divide by zero."
                )

            result[new_column] = (
                result[source_columns[0]] /
                result[source_columns[1]]
            )

        else:
            raise ValueError(
                f"Unsupported feature operation: {operation}"
            )

        logger.info(
            f"Feature '{new_column}' created successfully."
        )

        return result

    except Exception:
        logger.exception("Feature engineering failed.")
        raise
