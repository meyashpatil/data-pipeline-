
import duckdb
from src.utils.logger import setup_logger

logger = setup_logger("duckdb_engine")


def process_with_duckdb(
    data,
    operation="query",
    query=None,
    table_name="input_data"
):
    try:
        logger.info(f"Starting DuckDB processing: {operation}")

        # Create an in-memory DuckDB connection
        connection = duckdb.connect(database=":memory:")

        try:
            # Register the input DataFrame as a DuckDB table
            if operation != "query":
                connection.register(table_name, data)

            if operation == "query":
                if not query:
                    raise ValueError("SQL query is required.")

                result = connection.execute(query).fetchdf()

            elif operation == "count":
                result = connection.execute(
                    f'SELECT COUNT(*) AS total_records FROM "{table_name}"'
                ).fetchdf()

            elif operation == "describe":
                result = connection.execute(
                    f'DESCRIBE SELECT * FROM "{table_name}"'
                ).fetchdf()

            elif operation == "select":
                columns = query
                if not columns:
                    raise ValueError("Columns are required.")

                selected_columns = ", ".join(
                    f'"{column}"' for column in columns
                )

                result = connection.execute(
                    f'SELECT {selected_columns} FROM "{table_name}"'
                ).fetchdf()

            else:
                raise ValueError(
                    f"Unsupported DuckDB operation: {operation}"
                )

            logger.info("DuckDB processing completed.")
            return result

        finally:
            connection.close()

    except Exception:
        logger.exception("DuckDB processing failed.")
        raise
