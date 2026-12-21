
import duckdb
import pandas as pd
import re
from pathlib import Path

from src.utils.logger import setup_logger

logger = setup_logger("database_storage")


def validate_table_name(table_name):
    """Allow only simple SQL table names."""
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", table_name):
        raise ValueError("Invalid table name")

    return table_name


def write_to_database(data, table_name, db_path):
    """
    Save a Pandas DataFrame as a table in DuckDB.
    """
    db_path = Path(db_path)
    table_name = validate_table_name(table_name)

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input data must be a Pandas DataFrame")

        db_path.parent.mkdir(parents=True, exist_ok=True)

        logger.info(f"Writing data to database table: {table_name}")

        connection = duckdb.connect(str(db_path))

        try:
            connection.register("input_data", data)

            connection.execute(
                f"CREATE OR REPLACE TABLE {table_name} AS "
                "SELECT * FROM input_data"
            )
        finally:
            connection.close()

        logger.info(
            f"Database table created successfully: {table_name}"
        )

    except Exception:
        logger.exception(
            f"Failed to write database table: {table_name}"
        )
        raise


def read_from_database(table_name, db_path):
    """
    Read a table from DuckDB and return a Pandas DataFrame.
    """
    db_path = Path(db_path)
    table_name = validate_table_name(table_name)

    try:
        if not db_path.exists():
            raise FileNotFoundError(
                f"Database file not found: {db_path}"
            )

        logger.info(f"Reading database table: {table_name}")

        connection = duckdb.connect(str(db_path), read_only=True)

        try:
            data = connection.execute(
                f"SELECT * FROM {table_name}"
            ).fetchdf()
        finally:
            connection.close()

        logger.info(
            f"Database table loaded successfully. "
            f"Rows: {len(data)}, Columns: {len(data.columns)}"
        )

        return data

    except Exception:
        logger.exception(
            f"Failed to read database table: {table_name}"
        )
        raise
