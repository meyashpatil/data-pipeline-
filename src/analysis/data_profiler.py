
import pandas as pd

from src.utils.logger import setup_logger

logger = setup_logger("data_profiler")


def profile_data(data):
    """
    Automatically inspect a DataFrame and generate
    a profile describing its structure and data quality.
    """

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    if data.empty:
        raise ValueError("Cannot profile an empty DataFrame.")

    logger.info("Starting automatic data profiling")

    profile = {
        "row_count": int(data.shape[0]),
        "column_count": int(data.shape[1]),
        "duplicate_count": int(data.duplicated().sum()),
        "columns": [],
        "numeric_summary": {},
        "categorical_summary": {}
    }

    for column in data.columns:
        series = data[column]

        # Detect the column's general data category
        if pd.api.types.is_bool_dtype(series):
            column_type = "boolean"

        elif pd.api.types.is_numeric_dtype(series):
            column_type = "numeric"

        elif pd.api.types.is_datetime64_any_dtype(series):
            column_type = "datetime"

        else:
            column_type = "categorical"

        missing_count = int(series.isna().sum())

        column_info = {
            "name": str(column),
            "data_type": str(series.dtype),
            "detected_type": column_type,
            "missing_count": missing_count,
            "missing_percentage": round(
                (missing_count / len(data)) * 100, 2
            ),
            "unique_count": int(series.nunique())
        }

        profile["columns"].append(column_info)

        # Generate statistics for numeric columns
        if column_type == "numeric":
            profile["numeric_summary"][str(column)] = {
                "mean": (
                    float(series.mean())
                    if series.notna().any() else None
                ),
                "median": (
                    float(series.median())
                    if series.notna().any() else None
                ),
                "minimum": (
                    float(series.min())
                    if series.notna().any() else None
                ),
                "maximum": (
                    float(series.max())
                    if series.notna().any() else None
                )
            }

        # Generate frequency information for categorical columns
        elif column_type == "categorical":
            top_values = series.value_counts().head(5)

            profile["categorical_summary"][str(column)] = {
                str(key): int(value)
                for key, value in top_values.items()
            }

    logger.info("Automatic data profiling completed")

    return profile
