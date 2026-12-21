
import pandas as pd
import requests

from src.utils.logger import setup_logger

logger = setup_logger("api_source")


def ingest_api(api_url):
    """
    Fetch data from an API and return it
    as a Pandas DataFrame.
    """

    try:
        # Send GET request to the API
        logger.info(f"Starting API ingestion: {api_url}")

        response = requests.get(
            api_url,
            timeout=30
        )

        # Check whether the request was successful
        response.raise_for_status()

        # Convert API response into JSON
        response_data = response.json()

        # Validate the response structure
        if not isinstance(response_data, (list, dict)):
            raise ValueError(
                "API response must contain a JSON list or object."
            )

        # Convert JSON data into DataFrame
        data = pd.json_normalize(response_data)

        logger.info(
            f"API ingestion successful. "
            f"Rows: {len(data)}, Columns: {len(data.columns)}"
        )

        return data

    except Exception:
        logger.exception("API ingestion failed")
        raise
