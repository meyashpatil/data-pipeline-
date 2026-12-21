
from src.processing.pandas_engine import process_with_pandas
from src.processing.polars_engine import process_with_polars
from src.processing.pyspark_engine import process_with_pyspark
from src.processing.duckdb_engine import process_with_duckdb

from src.utils.logger import setup_logger

logger = setup_logger("processing_pipeline")


def run_processing(data, engine="pandas", operation="copy", **kwargs):
    try:
        logger.info(f"Starting processing using {engine} engine.")

        if engine == "pandas":
            result = process_with_pandas(
                data, operation=operation, **kwargs
            )

        elif engine == "polars":
            result = process_with_polars(
                data, operation=operation, **kwargs
            )

        elif engine == "pyspark":
            result = process_with_pyspark(
                data, operation=operation, **kwargs
            )

        elif engine == "duckdb":
            result = process_with_duckdb(
                data, operation=operation, **kwargs
            )

        else:
            raise ValueError(f"Unsupported processing engine: {engine}")

        logger.info(f"Processing completed using {engine} engine.")
        return result

    except Exception:
        logger.exception("Processing pipeline failed.")
        raise
