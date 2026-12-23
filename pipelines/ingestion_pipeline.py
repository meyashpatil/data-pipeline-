
import pandas as pd
from pathlib import Path

from src.ingestion.csv_source import ingest_csv
from src.ingestion.json_source import ingest_json
from src.ingestion.api_source import ingest_api
from src.ingestion.kaggle_source import ingest_kaggle_dataset
from src.ingestion.database_source import ingest_database

from src.utils.logger import setup_logger

logger = setup_logger("ingestion_pipeline")


def read_parquet_safely(file_path):
    """
    Read Parquet using Pandas/PyArrow first
    and DuckDB as a fallback.

    Polars is intentionally excluded because it
    previously crashed on invalid timezone metadata.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Parquet file not found: {file_path}"
        )

    errors = []

    # ==========================================
    # METHOD 1: PANDAS / PYARROW
    # ==========================================

    try:
        logger.info(
            "Attempting Parquet ingestion using Pandas."
        )

        data = pd.read_parquet(
            file_path,
            engine="pyarrow"
        )

        logger.info(
            "Parquet successfully read using Pandas."
        )

        return data

    except Exception as error:
        errors.append(f"Pandas/PyArrow: {error}")

        logger.warning(
            f"Pandas Parquet reading failed: {error}"
        )

    # ==========================================
    # METHOD 2: DUCKDB
    # ==========================================

    connection = None

    try:
        import duckdb

        logger.info(
            "Attempting Parquet ingestion using DuckDB."
        )

        connection = duckdb.connect(
            database=":memory:"
        )

        safe_path = (
            str(file_path.resolve())
            .replace("\\", "/")
            .replace("'", "''")
        )

        data = connection.execute(
            f"SELECT * FROM read_parquet('{safe_path}')"
        ).fetchdf()

        logger.info(
            "Parquet successfully read using DuckDB. "
            f"Rows: {len(data)}, "
            f"Columns: {len(data.columns)}"
        )

        return data

    except Exception as error:
        errors.append(f"DuckDB: {error}")

        logger.exception(
            "DuckDB Parquet reading failed."
        )

    finally:
        if connection is not None:
            connection.close()

    # ==========================================
    # BOTH METHODS FAILED
    # ==========================================

    error_details = "\n".join(errors)

    raise RuntimeError(
        "Unable to read this Parquet file.\n"
        "Both Pandas/PyArrow and DuckDB failed.\n"
        "The file may contain corrupted or "
        "incompatible Parquet metadata.\n\n"
        f"Reading errors:\n{error_details}"
    )


def run_ingestion(source_type, **kwargs):
    """
    Central ingestion dispatcher.

    Supports:
    CSV, JSON, Excel, Parquet, API, Kaggle
    and Database sources.
    """

    try:
        source_type = source_type.lower().strip()

        logger.info(
            f"Starting ingestion for source: {source_type}"
        )

        # ==========================================
        # 1. CSV
        # ==========================================

        if source_type == "csv":
            data = ingest_csv(kwargs["file_path"])

        # ==========================================
        # 2. JSON
        # ==========================================

        elif source_type == "json":
            data = ingest_json(kwargs["file_path"])

        # ==========================================
        # 3. EXCEL
        # ==========================================

        elif source_type == "excel":
            data = pd.read_excel(
                kwargs["file_path"]
            )

        # ==========================================
        # 4. PARQUET
        # ==========================================

        elif source_type == "parquet":
            data = read_parquet_safely(
                kwargs["file_path"]
            )

        # ==========================================
        # 5. API
        # ==========================================

        elif source_type == "api":
            data = ingest_api(
                kwargs["api_url"]
            )

        # ==========================================
        # 6. KAGGLE
        # ==========================================

        elif source_type == "kaggle":
            data = ingest_kaggle_dataset(
                kwargs["dataset_slug"],
                kwargs.get(
                    "destination",
                    "data/raw"
                )
            )

        # ==========================================
        # 7. DATABASE
        # ==========================================

        elif source_type == "database":
            data = ingest_database(
                kwargs["db_path"],
                kwargs["query"]
            )

        else:
            raise ValueError(
                f"Unsupported ingestion source: {source_type}"
            )

        # ==========================================
        # VALIDATION
        # ==========================================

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
            f"Ingestion completed successfully. "
            f"Source: {source_type}, "
            f"Rows: {len(data)}, "
            f"Columns: {len(data.columns)}"
        )

        return data

    except Exception:
        logger.exception(
            "Data ingestion failed."
        )
        raise
