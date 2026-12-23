
import os
import sys
import pandas as pd

from src.processing.pandas_engine import process_with_pandas
from src.processing.polars_engine import process_with_polars
from src.processing.pyspark_engine import process_with_pyspark
from src.processing.duckdb_engine import process_with_duckdb

from src.utils.logger import setup_logger

logger = setup_logger("processing_pipeline")


def run_processing(data, engine="pandas", operation="copy", **kwargs):
    """
    Central processing dispatcher.

    Accepts a Pandas DataFrame and routes it to the
    selected processing engine.

    Returns tabular results as Pandas DataFrames.
    """

    try:
        # ==========================================
        # INPUT VALIDATION
        # ==========================================

        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        if data.empty:
            raise ValueError("Input DataFrame is empty.")

        if not isinstance(engine, str):
            raise TypeError("Engine must be a string.")

        if not isinstance(operation, str):
            raise TypeError("Operation must be a string.")

        engine = engine.lower().strip()
        operation = operation.lower().strip()

        logger.info(
            f"Starting processing using {engine} engine."
        )

        # ==========================================
        # 1. PANDAS ENGINE
        # ==========================================

        if engine == "pandas":

            result = process_with_pandas(
                data,
                operation=operation,
                **kwargs
            )

        # ==========================================
        # 2. POLARS ENGINE
        # ==========================================

        elif engine == "polars":

            import polars as pl

            # Create a separate copy of the original data.
            prepared_data = data.copy(deep=True)

            # Handle mixed-type object columns safely.
            for column in prepared_data.columns:

                if prepared_data[column].dtype == "object":

                    cleaned = prepared_data[column].replace(
                        r"^\s*$",
                        pd.NA,
                        regex=True
                    )

                    numeric_values = pd.to_numeric(
                        cleaned,
                        errors="coerce"
                    )

                    original_count = cleaned.notna().sum()
                    numeric_count = numeric_values.notna().sum()

                    # Convert to numeric only if all non-empty
                    # values are valid numeric values.
                    if (
                        original_count > 0
                        and original_count == numeric_count
                    ):

                        prepared_data[column] = numeric_values

                    else:

                        # Preserve mixed text columns as strings.
                        prepared_data[column] = cleaned.astype("string")

            logger.info(
                "Converting prepared Pandas DataFrame to Polars."
            )

            polars_data = pl.from_pandas(
                prepared_data,
                nan_to_null=True
            )

            polars_kwargs = kwargs.copy()

            if operation == "sort":

                ascending = polars_kwargs.pop(
                    "ascending",
                    True
                )

                polars_kwargs["descending"] = not ascending

            result = process_with_polars(
                polars_data,
                operation=operation,
                **polars_kwargs
            )

            if isinstance(result, pl.DataFrame):

                result = result.to_pandas()

            logger.info(
                "Polars processing completed successfully."
            )

        # ==========================================
        # 3. PYSPARK ENGINE
        # ==========================================

        elif engine == "pyspark":

            # Use the same Python interpreter as the project.
            os.environ["PYSPARK_PYTHON"] = sys.executable
            os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

            from pyspark.sql import SparkSession
            from pyspark.sql import DataFrame as SparkDataFrame

            spark = None

            try:

                spark = (
                    SparkSession.builder
                    .appName("DataEngineeringPipeline")
                    .master("local[2]")
                    .config(
                        "spark.driver.host",
                        "127.0.0.1"
                    )
                    .config(
                        "spark.driver.bindAddress",
                        "127.0.0.1"
                    )
                    .config(
                        "spark.pyspark.python",
                        sys.executable
                    )
                    .config(
                        "spark.pyspark.driver.python",
                        sys.executable
                    )
                    .config(
                        "spark.sql.execution.arrow.pyspark.enabled",
                        "false"
                    )
                    .getOrCreate()
                )

                spark.sparkContext.setLogLevel("ERROR")

                logger.info(
                    "PySpark session started successfully."
                )

                spark_data = spark.createDataFrame(data)

                result = process_with_pyspark(
                    spark_data,
                    operation=operation,
                    **kwargs
                )

                if isinstance(result, SparkDataFrame):

                    result = result.toPandas()

                logger.info(
                    "PySpark processing completed successfully."
                )

            finally:

                if spark is not None:

                    spark.stop()

                    logger.info(
                        "PySpark session stopped."
                    )

        # ==========================================
        # 4. DUCKDB ENGINE
        # ==========================================

        elif engine == "duckdb":

            duckdb_operation = operation
            duckdb_kwargs = {}

            if operation == "copy":

                duckdb_operation = "copy"

            elif operation == "select":

                duckdb_kwargs["query"] = kwargs["columns"]

            elif operation == "query":

                duckdb_kwargs["query"] = kwargs.get("query")

            elif operation == "sort":

                columns = kwargs["columns"]

                if isinstance(columns, str):
                    columns = [columns]

                ascending = kwargs.get("ascending", True)

                if isinstance(ascending, bool):

                    directions = [ascending] * len(columns)

                else:

                    directions = list(ascending)

                if len(directions) != len(columns):

                    raise ValueError(
                        "Sort directions must match the number of columns."
                    )

                order_parts = []

                for column, is_ascending in zip(
                    columns,
                    directions
                ):

                    if column not in data.columns:

                        raise ValueError(
                            f"Column not found: {column}"
                        )

                    safe_column = (
                        '"'
                        + str(column).replace('"', '""')
                        + '"'
                    )

                    direction = (
                        "ASC" if is_ascending else "DESC"
                    )

                    order_parts.append(
                        f"{safe_column} {direction}"
                    )

                sql = (
                    'SELECT * FROM "input_data" ORDER BY '
                    + ", ".join(order_parts)
                )

                duckdb_operation = "query"
                duckdb_kwargs["query"] = sql

            result = process_with_duckdb(
                data,
                operation=duckdb_operation,
                **duckdb_kwargs
            )

        # ==========================================
        # INVALID ENGINE
        # ==========================================

        else:

            raise ValueError(
                f"Unsupported processing engine: {engine}"
            )

        logger.info(
            f"Processing completed using {engine} engine."
        )

        return result

    except Exception:

        logger.exception(
            "Processing pipeline failed."
        )

        raise
