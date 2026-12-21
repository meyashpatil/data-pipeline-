
import pandas as pd
from pathlib import Path

from src.utils.logger import setup_logger

logger = setup_logger("parquet_storage")


def read_parquet(file_path):
    """
    Read a Parquet file and return it as a Pandas DataFrame.
    """
    file_path = Path(file_path)

    try:
        if not file_path.exists():
            raise FileNotFoundError(
                f"Parquet file not found: {file_path}"
            )

        logger.info(f"Reading Parquet file: {file_path}")

        data = pd.read_parquet(file_path)

        logger.info(
            f"Parquet loaded successfully. Rows: {len(data)}, "
            f"Columns: {len(data.columns)}"
        )

        return data

    except Exception:
        logger.exception(
            f"Failed to read Parquet: {file_path}"
        )
        raise


def write_parquet(data, file_path):
    """
    Save a Pandas DataFrame into Parquet format.
    """
    file_path = Path(file_path)

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError(
                "Input data must be a Pandas DataFrame"
            )

        file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        logger.info(f"Writing Parquet file: {file_path}")

        data.to_parquet(
            file_path,
            index=False,
            engine="pyarrow"
        )

        logger.info(
            f"Parquet saved successfully. Rows: {len(data)}"
        )

    except Exception:
        logger.exception(
            f"Failed to write Parquet: {file_path}"
        )
        raise
