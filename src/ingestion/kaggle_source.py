
import subprocess
from pathlib import Path

from src.utils.logger import setup_logger

logger = setup_logger("kaggle_source")


def ingest_kaggle_dataset(dataset_slug, destination="data/raw"):
    """
    Download a dataset from Kaggle into the raw data folder.
    """

    try:
        destination = Path(destination)
        destination.mkdir(parents=True, exist_ok=True)

        logger.info(f"Starting Kaggle ingestion: {dataset_slug}")

        command = [
            "kaggle",
            "datasets",
            "download",
            "-d",
            dataset_slug,
            "-p",
            str(destination),
            "--unzip"
        ]

        subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True
        )

        downloaded_files = list(destination.iterdir())

        logger.info(
            f"Kaggle ingestion successful. "
            f"Files found: {len(downloaded_files)}"
        )

        return downloaded_files

    except subprocess.CalledProcessError as error:
        logger.error(f"Kaggle download failed: {error.stderr}")
        raise

    except Exception:
        logger.exception("Kaggle ingestion failed")
        raise
