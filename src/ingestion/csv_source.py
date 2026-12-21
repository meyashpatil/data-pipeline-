
import pandas as pd
from pathlib import Path

from src.utils.logger import setup_logger

logger = setup_logger("csv_source")


def ingest_csv(file_path):
    """
    Read a CSV file and return data as a Pandas DataFrame.
    """

    try:
        # Convert file path into Path object
        file_path = Path(file_path)

        # Check whether file exists
        if not file_path.exists():
            raise FileNotFoundError(
                f"CSV file not found: {file_path}"
            )

        # Check file extension
        if file_path.suffix.lower() != ".csv":
            raise ValueError(
                "Invalid file format. Expected CSV."
            )

        logger.info(f"Starting CSV ingestion: {file_path}")

        # Read CSV file
        data = pd.read_csv(file_path)

        logger.info(
            f"CSV ingestion successful. "
            f"Rows: {len(data)}, Columns: {len(data.columns)}"
        )

        return data

    except Exception:
        logger.exception("CSV ingestion failed")
        raise
