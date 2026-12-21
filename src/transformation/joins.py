
import pandas as pd

from src.utils.logger import setup_logger

logger = setup_logger("joins")


def join_data(
    left_data,
    right_data,
    join_column,
    join_type="inner"
):
    """
    Join two DataFrames using a common column.
    """

    try:
        if not isinstance(left_data, pd.DataFrame):
            raise TypeError("Left input must be a Pandas DataFrame.")

        if not isinstance(right_data, pd.DataFrame):
            raise TypeError("Right input must be a Pandas DataFrame.")

        if join_column not in left_data.columns:
            raise ValueError(
                f"Join column '{join_column}' not found in left DataFrame."
            )

        if join_column not in right_data.columns:
            raise ValueError(
                f"Join column '{join_column}' not found in right DataFrame."
            )

        supported_joins = ["inner", "left", "right", "outer"]

        if join_type not in supported_joins:
            raise ValueError(
                f"Unsupported join type: {join_type}"
            )

        logger.info(
            f"Joining datasets using {join_type} join."
        )

        joined_data = pd.merge(
            left_data,
            right_data,
            on=join_column,
            how=join_type
        )

        logger.info(
            f"Data joining completed. Records: {len(joined_data)}"
        )

        return joined_data

    except Exception:
        logger.exception("Data joining failed.")
        raise
