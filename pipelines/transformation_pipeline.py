
from src.transformation.filtering import filter_data
from src.transformation.aggregation import aggregate_data
from src.transformation.feature_engineering import create_feature
from src.transformation.joins import join_data

from src.utils.logger import setup_logger

logger = setup_logger("transformation_pipeline")


def run_transformation(data, transformations=None):
    """
    Execute configured transformations.

    If no transformations are configured, return
    the original dataset without modifying it.
    """

    try:
        logger.info("Starting Transformation Pipeline.")

        if transformations is None:
            transformations = []

        if not transformations:
            logger.info(
                "No transformations configured. "
                "Keeping the original dataset."
            )
            return data.copy()

        transformed_data = data.copy()

        for step in transformations:

            operation = step.get("operation")
            parameters = step.get("parameters", {})

            logger.info(
                f"Executing transformation: {operation}"
            )

            if operation == "filter":
                transformed_data = filter_data(
                    transformed_data,
                    **parameters
                )

            elif operation == "aggregate":
                transformed_data = aggregate_data(
                    transformed_data,
                    **parameters
                )

            elif operation == "feature":
                transformed_data = create_feature(
                    transformed_data,
                    **parameters
                )

            elif operation == "join":
                transformed_data = join_data(
                    transformed_data,
                    **parameters
                )

            else:
                raise ValueError(
                    f"Unsupported transformation: {operation}"
                )

        logger.info("Transformation Pipeline completed.")

        return transformed_data

    except Exception:
        logger.exception("Transformation Pipeline failed.")
        raise
