
import pandas as pd
from pathlib import Path

from src.utils.logger import setup_logger

logger = setup_logger("json_source")


def ingest_json(file_path):
    """
    Read a JSON file and return its data as a Pandas DataFrame.
    """

    try:
        # Convert file path into Path object
        file_path = Path(file_path)

        # Check whether file exists
        if not file_path.exists():
            raise FileNotFoundError(
                f"JSON file not found: {file_path}"
            )

        # Validate file extension
        if file_path.suffix.lower() != ".json":
            raise ValueError(
                "Invalid file format. Expected JSON."
            )

        # Log ingestion start
        logger.info(f"Starting JSON ingestion: {file_path}")

        # Read JSON data
        data = pd.read_json(file_path)

        # Log successful ingestion
        logger.info(
            f"JSON ingestion successful. "
            f"Rows: {len(data)}, Columns: {len(data.columns)}"
        )

        return data

    except Exception:
        logger.exception("JSON ingestion failed")
        raise
