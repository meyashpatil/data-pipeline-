
import json
from pathlib import Path
from datetime import datetime

from src.storage.csv_storage import write_csv
from src.storage.parquet_storage import write_parquet
from src.storage.database_storage import write_to_database

from src.utils.logger import setup_logger

logger = setup_logger("bronze_pipeline")


def save_to_bronze(
    data,
    source_name,
    file_format="parquet",
    table_name=None
):
    """
    Save original ingested data into the Bronze Layer.
    Also maintain metadata about each saved dataset.
    """

    try:
        bronze_folder = Path("data/bronze")
        bronze_folder.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        if file_format == "parquet":
            file_path = bronze_folder / f"{source_name}_{timestamp}.parquet"
            write_parquet(data, file_path)

        elif file_format == "csv":
            file_path = bronze_folder / f"{source_name}_{timestamp}.csv"
            write_csv(data, file_path)

        elif file_format == "database":

            if not table_name:
                raise ValueError("Table name is required for database storage.")

            db_path = bronze_folder / "bronze.duckdb"

            write_to_database(data, table_name, db_path)

            file_path = db_path

        else:
            raise ValueError("Unsupported Bronze storage format.")

        # Create metadata folder
        metadata_folder = Path("data/metadata")
        metadata_folder.mkdir(parents=True, exist_ok=True)

        metadata_file = metadata_folder / "bronze_metadata.json"

        # Read existing metadata
        if metadata_file.exists():
            with open(metadata_file, "r", encoding="utf-8") as file:
                metadata = json.load(file)
        else:
            metadata = []

        if not isinstance(metadata, list):
            raise ValueError("Bronze metadata must contain a JSON list.")

        # Create metadata record
        metadata_record = {
            "source_name": source_name,
            "ingestion_timestamp": datetime.now().isoformat(timespec="seconds"),
            "storage_format": file_format,
            "record_count": len(data),
            "column_count": len(data.columns),
            "columns": list(data.columns),
            "storage_path": str(file_path)
        }

        metadata.append(metadata_record)

        # Save updated metadata
        with open(metadata_file, "w", encoding="utf-8") as file:
            json.dump(metadata, file, indent=4)

        logger.info(f"Bronze data saved successfully: {file_path}")
        logger.info(f"Bronze metadata updated: {metadata_file}")

        return file_path

    except Exception:
        logger.exception("Bronze data storage failed")
        raise
