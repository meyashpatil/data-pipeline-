
from src.cleaning.data_types import standardize_data_types
from src.cleaning.duplicates import remove_duplicates
from src.cleaning.missing_values import handle_missing_values
from src.cleaning.validation import validate_data

from src.utils.logger import setup_logger

logger = setup_logger("cleaning_pipeline")


def run_cleaning(data, cleaning_config=None):
    """
    Run configurable, dataset-independent cleaning operations.
    """

    try:
        logger.info("Starting Silver Layer cleaning process.")

        if cleaning_config is None:
            cleaning_config = {}

        # Step 1: Standardize data types
        if cleaning_config.get("standardize_data_types", True):
            logger.info("Standardizing data types.")
            data = standardize_data_types(data)

        # Step 2: Handle missing values
        if cleaning_config.get("handle_missing_values", True):
            logger.info("Handling missing values.")
            data = handle_missing_values(data)

        # Step 3: Remove duplicate records
        if cleaning_config.get("remove_duplicates", True):
            logger.info("Removing duplicate records.")
            data = remove_duplicates(data)

        # Step 4: Validate cleaned data
        if cleaning_config.get("validate_data", True):
            validation_results = validate_data(data)
        else:
            validation_results = {
                "is_valid": True,
                "message": "Validation was disabled."
            }

        logger.info(
            f"Cleaning completed. "
            f"Data valid: {validation_results['is_valid']}"
        )

        return data, validation_results

    except Exception:
        logger.exception("Silver Layer cleaning process failed.")
        raise
