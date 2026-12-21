
import pandas as pd

from src.utils.logger import setup_logger

logger = setup_logger("filtering")


def filter_data(data, column, operator, value):
    """
    Filter DataFrame records based on a condition.
    """

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        if column not in data.columns:
            raise ValueError(f"Column '{column}' does not exist.")

        logger.info(
            f"Filtering data: {column} {operator} {value}"
        )

        conditions = {
            "==": data[column] == value,
            "!=": data[column] != value,
            ">": data[column] > value,
            "<": data[column] < value,
            ">=": data[column] >= value,
            "<=": data[column] <= value
        }

        if operator not in conditions:
            raise ValueError(f"Unsupported operator: {operator}")

        filtered_data = data.loc[conditions[operator]].copy()

        logger.info(
            f"Filtering completed. Records remaining: {len(filtered_data)}"
        )

        return filtered_data

    except Exception:
        logger.exception("Data filtering failed.")
        raise
