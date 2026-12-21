
import pandas as pd

from src.ingestion.csv_source import ingest_csv
from src.ingestion.json_source import ingest_json
from src.ingestion.api_source import ingest_api
from src.ingestion.kaggle_source import ingest_kaggle_dataset
from src.ingestion.database_source import ingest_database

from src.utils.logger import setup_logger

logger = setup_logger("ingestion_pipeline")


def run_ingestion(source_type, **kwargs):
    """
    Central ingestion dispatcher.

    Supports local CSV, JSON, Excel and Parquet files,
    along with API, Kaggle and database sources.
    """

    try:
        logger.info(
            f"Starting ingestion for source: {source_type}"
        )

        if source_type == "csv":

            data = ingest_csv(kwargs["file_path"])

        elif source_type == "json":

            data = ingest_json(kwargs["file_path"])

        elif source_type == "excel":

            data = pd.read_excel(kwargs["file_path"])

        elif source_type == "parquet":

            data = pd.read_parquet(kwargs["file_path"])

        elif source_type == "api":

            data = ingest_api(kwargs["api_url"])

        elif source_type == "kaggle":

            data = ingest_kaggle_dataset(
                kwargs["dataset_slug"],
                kwargs.get("destination", "data/raw")
            )

        elif source_type == "database":

            data = ingest_database(
                kwargs["db_path"],
                kwargs["query"]
            )

        else:

            raise ValueError(
                f"Unsupported ingestion source: {source_type}"
            )

        if source_type != "kaggle":
            if not isinstance(data, pd.DataFrame):
                raise TypeError(
                    f"Ingestion source '{source_type}' "
                    "did not return a Pandas DataFrame."
                )

            if data.empty:
                raise ValueError(
                    "The ingested dataset is empty."
                )

        logger.info(
            f"Ingestion completed for source: {source_type}"
        )

        return data

    except Exception:
        logger.exception("Data ingestion failed.")
        raise
