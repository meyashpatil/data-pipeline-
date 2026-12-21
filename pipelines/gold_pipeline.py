
import json
import pandas as pd

from pathlib import Path
from datetime import datetime

from src.storage.csv_storage import write_csv
from src.storage.parquet_storage import write_parquet
from src.storage.database_storage import write_to_database

from src.utils.logger import setup_logger

logger = setup_logger("gold_pipeline")


def run_gold(
    data,
    dataset_name,
    file_format="parquet",
    table_name=None
):
    try:
        logger.info("Starting Gold Layer pipeline.")

        if not isinstance(data, pd.DataFrame):
            raise TypeError("Gold Layer input must be a Pandas DataFrame.")

        if data.empty:
            raise ValueError("Cannot save an empty Gold dataset.")

        gold_folder = Path("data/gold")
        gold_folder.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        if file_format == "parquet":
            file_path = gold_folder / f"{dataset_name}_{timestamp}.parquet"
            write_parquet(data, file_path)

        elif file_format == "csv":
            file_path = gold_folder / f"{dataset_name}_{timestamp}.csv"
            write_csv(data, file_path)

        elif file_format == "database":
            if not table_name:
                raise ValueError("Table name is required for database storage.")

            db_path = gold_folder / "gold.duckdb"
            write_to_database(data, table_name, db_path)
            file_path = db_path

        else:
            raise ValueError("Unsupported Gold storage format.")

        metadata_folder = Path("data/metadata")
        metadata_folder.mkdir(parents=True, exist_ok=True)

        metadata_file = metadata_folder / "gold_metadata.json"

        if metadata_file.exists():
            with open(metadata_file, "r", encoding="utf-8") as file:
                metadata = json.load(file)
        else:
            metadata = []

        if not isinstance(metadata, list):
            raise ValueError("Gold metadata must contain a JSON list.")

        metadata_record = {
            "dataset_name": dataset_name,
            "creation_timestamp": datetime.now().isoformat(timespec="seconds"),
            "storage_format": file_format,
            "record_count": len(data),
            "column_count": len(data.columns),
            "columns": list(data.columns),
            "storage_path": str(file_path)
        }

        metadata.append(metadata_record)

        with open(metadata_file, "w", encoding="utf-8") as file:
            json.dump(metadata, file, indent=4)

        logger.info(f"Gold data saved successfully: {file_path}")
        logger.info("Gold metadata updated successfully.")

        return file_path

    except Exception:
        logger.exception("Gold Layer pipeline failed.")
        raise
