
import json
from pathlib import Path
from datetime import datetime

from pipelines.cleaning_pipeline import run_cleaning

from src.storage.csv_storage import write_csv
from src.storage.parquet_storage import write_parquet
from src.storage.database_storage import write_to_database

from src.utils.logger import setup_logger

logger = setup_logger("silver_pipeline")


def run_silver(
    data,
    source_name,
    file_format="parquet",
    table_name=None,
    cleaning_config=None
):
    """
    Clean, validate and store data in the Silver Layer.

    Supports configurable cleaning operations and maintains
    Silver Layer metadata.
    """

    try:
        logger.info("Starting Silver Layer pipeline.")

        # Step 1: Clean and validate data
        cleaned_data, validation_results = run_cleaning(
            data,
            cleaning_config
        )

        # Step 2: Stop if validation fails
        if not validation_results["is_valid"]:
            raise ValueError(
                f"Silver data validation failed: "
                f"{validation_results.get('issues', validation_results)}"
            )

        # Step 3: Create Silver folder
        silver_folder = Path("data/silver")
        silver_folder.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Step 4: Save cleaned data
        if file_format == "parquet":

            file_path = silver_folder / (
                f"{source_name}_{timestamp}.parquet"
            )

            write_parquet(cleaned_data, file_path)

        elif file_format == "csv":

            file_path = silver_folder / (
                f"{source_name}_{timestamp}.csv"
            )

            write_csv(cleaned_data, file_path)

        elif file_format == "database":

            if not table_name:
                raise ValueError(
                    "Table name is required for database storage."
                )

            db_path = silver_folder / "silver.duckdb"

            write_to_database(
                cleaned_data,
                table_name,
                db_path
            )

            file_path = db_path

        else:
            raise ValueError(
                f"Unsupported Silver storage format: {file_format}"
            )

        # Step 5: Update Silver metadata
        metadata_folder = Path("data/metadata")
        metadata_folder.mkdir(parents=True, exist_ok=True)

        metadata_file = metadata_folder / "silver_metadata.json"

        if metadata_file.exists():
            with open(metadata_file, "r", encoding="utf-8") as file:
                metadata = json.load(file)
        else:
            metadata = []

        if not isinstance(metadata, list):
            raise ValueError(
                "Silver metadata must contain a JSON list."
            )

        metadata_record = {
            "source_name": source_name,
            "cleaning_timestamp": datetime.now().isoformat(
                timespec="seconds"
            ),
            "storage_format": file_format,
            "record_count": len(cleaned_data),
            "column_count": len(cleaned_data.columns),
            "columns": [str(column) for column in cleaned_data.columns],
            "validation_status": validation_results["is_valid"],
            "validation_results": validation_results,
            "storage_path": str(file_path)
        }

        metadata.append(metadata_record)

        with open(metadata_file, "w", encoding="utf-8") as file:
            json.dump(metadata, file, indent=4, default=str)

        logger.info(
            f"Silver data saved successfully: {file_path}"
        )
        logger.info(
            f"Silver metadata updated: {metadata_file}"
        )

        return file_path, validation_results, cleaned_data

    except Exception:
        logger.exception("Silver Layer pipeline failed.")
        raise
