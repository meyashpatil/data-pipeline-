
import pandas as pd

from src.utils.logger import setup_logger

logger = setup_logger("aggregation")


def aggregate_data(data, group_by, aggregations):
    """
    Group data and perform aggregation operations.
    """

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        # Validate grouping columns
        if not all(column in data.columns for column in group_by):
            raise ValueError("One or more grouping columns do not exist.")

        # Validate aggregation columns
        for column in aggregations:
            if column not in data.columns:
                raise ValueError(
                    f"Aggregation column '{column}' does not exist."
                )

        logger.info("Starting data aggregation.")

        aggregated_data = (
            data.groupby(group_by)
            .agg(aggregations)
            .reset_index()
        )

        logger.info("Data aggregation completed.")

        return aggregated_data

    except Exception:
        logger.exception("Data aggregation failed.")
        raise
