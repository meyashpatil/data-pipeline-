
import pandas as pd
from pathlib import Path

from src.utils.logger import setup_logger

logger = setup_logger("parquet_storage")


def read_parquet(file_path):
    """
    Read a Parquet file and return it as a Pandas DataFrame.
    """

    file_path = Path(file_path)

    try:
        if not file_path.exists():
            raise FileNotFoundError(
                f"Parquet file not found: {file_path}"
            )

        logger.info(f"Reading Parquet file: {file_path}")

        data = pd.read_parquet(file_path)

        logger.info(
            f"Parquet loaded successfully. Rows: {len(data)}, "
            f"Columns: {len(data.columns)}"
        )

        return data

    except Exception:
        logger.exception(
            f"Failed to read Parquet: {file_path}"
        )
        raise


def prepare_data_for_parquet(data):
    """
    Normalize mixed-type object columns so PyArrow
    can safely save them into Parquet.
    """

    prepared_data = data.copy(deep=True)

    for column in prepared_data.columns:

        if prepared_data[column].dtype == "object":

            original = prepared_data[column]

            cleaned = original.replace(
                r"^\s*$",
                pd.NA,
                regex=True
            )

            numeric_values = pd.to_numeric(
                cleaned,
                errors="coerce"
            )

            original_non_missing = cleaned.notna().sum()
            converted_non_missing = numeric_values.notna().sum()

            if (
                original_non_missing > 0
                and original_non_missing == converted_non_missing
            ):

                prepared_data[column] = numeric_values

            else:

                prepared_data[column] = original.astype("string")

    return prepared_data


def write_parquet(data, file_path):
    """
    Save a Pandas DataFrame into Parquet format.
    Handles mixed data types and provides debugging information.
    """

    file_path = Path(file_path)

    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError(
                "Input data must be a Pandas DataFrame"
            )

        file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        logger.info(f"Writing Parquet file: {file_path}")

        # Prepare data
        prepared_data = prepare_data_for_parquet(data)

        # DEBUG INFORMATION
        print("\n--- PARQUET DEBUG ---")

        for column in prepared_data.columns:

            if column == "speech_sentiment_score":

                print("Column dtype:", prepared_data[column].dtype)

                print("Sample values:")
                print(
                    prepared_data[column].head(20).tolist()
                )

                print("Value types:")
                print(
                    prepared_data[column].map(
                        lambda x: type(x).__name__
                    ).value_counts()
                )

        # Save Parquet
        prepared_data.to_parquet(
            file_path,
            index=False,
            engine="pyarrow"
        )

        logger.info(
            f"Parquet saved successfully. Rows: {len(data)}, "
            f"Columns: {len(data.columns)}"
        )

    except Exception:
        logger.exception(
            f"Failed to write Parquet: {file_path}"
        )
        raise
