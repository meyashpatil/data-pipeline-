
import duckdb
import re

from src.utils.logger import setup_logger

logger = setup_logger("duckdb_engine")


def process_with_duckdb(
    data,
    operation="select",
    query=None,
    table_name="input_data"
):
    """
    Process a Pandas DataFrame using DuckDB SQL.
    Returns a Pandas DataFrame.
    """

    try:
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", table_name):
            raise ValueError("Invalid table name.")

        logger.info(
            f"Starting DuckDB processing: {operation}"
        )

        connection = duckdb.connect(database=":memory:")

        try:
            # Register the incoming Pandas DataFrame.
            connection.register(table_name, data)

            if operation == "copy":
                sql = f'SELECT * FROM "{table_name}"'

            elif operation == "query":
                if not query:
                    raise ValueError("SQL query is required.")

                sql = query

            elif operation == "count":
                sql = (
                    f'SELECT COUNT(*) AS total_records '
                    f'FROM "{table_name}"'
                )

            elif operation == "describe":
                sql = f'DESCRIBE SELECT * FROM "{table_name}"'

            elif operation == "select":
                if not query:
                    raise ValueError("Columns are required.")

                if isinstance(query, str):
                    query = [query]

                selected_columns = ", ".join(
                    '"' + str(column).replace('"', '""') + '"'
                    for column in query
                )

                sql = (
                    f'SELECT {selected_columns} '
                    f'FROM "{table_name}"'
                )

            else:
                raise ValueError(
                    f"Unsupported DuckDB operation: {operation}"
                )

            result = connection.execute(sql).fetchdf()

            logger.info("DuckDB processing completed.")

            return result

        finally:
            connection.close()

    except Exception:
        logger.exception("DuckDB processing failed.")
        raise
