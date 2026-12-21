
import duckdb
from pathlib import Path

from src.utils.logger import setup_logger

logger = setup_logger("database_source")


def ingest_database(db_path, query):
    """
    Extract data from a DuckDB database using an SQL query.
    Return the result as a Pandas DataFrame.
    """

    try:
        db_path = Path(db_path)

        if not db_path.exists():
            raise FileNotFoundError(
                f"Database file not found: {db_path}"
            )

        logger.info(f"Starting database ingestion: {db_path}")

        connection = duckdb.connect(str(db_path), read_only=True)

        data = connection.execute(query).fetchdf()

        connection.close()

        logger.info(
            f"Database ingestion successful. "
            f"Rows: {len(data)}, Columns: {len(data.columns)}"
        )

        return data

    except Exception:
        logger.exception("Database ingestion failed")
        raise
