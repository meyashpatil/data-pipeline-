
import pandas as pd
from pathlib import Path

from src.utils.logger import setup_logger


logger = setup_logger("csv_storage")


def read_csv(file_path):
    """
    Read a CSV file and return it as a Pandas DataFrame.
    """

    file_path = Path(file_path)

    try:
        if not file_path.exists():
            raise FileNotFoundError(
                f"CSV file not found: {file_path}"
            )

        logger.info(f"Reading CSV file: {file_path}")

        data = pd.read_csv(file_path)

        logger.info(
            f"CSV loaded successfully. Rows: {len(data)}, "
            f"Columns: {len(data.columns)}"
        )

        return data

    except Exception:
        logger.exception(f"Failed to read CSV: {file_path}")
        raise


def write_csv(data, file_path):
    """
    Save a Pandas DataFrame into a CSV file.
    """

    file_path = Path(file_path)

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input data must be a Pandas DataFrame")

        file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        logger.info(f"Writing CSV file: {file_path}")

        data.to_csv(file_path, index=False)

        logger.info(
            f"CSV saved successfully. Rows: {len(data)}"
        )

    except Exception:
        logger.exception(f"Failed to write CSV: {file_path}")
        raise
