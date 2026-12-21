
from pathlib import Path

from src.utils.logger import setup_logger

logger = setup_logger("file_detector")


SUPPORTED_FORMATS = {
    ".csv": "csv",
    ".json": "json",
    ".xlsx": "excel",
    ".xls": "excel",
    ".parquet": "parquet",
}


def detect_file_format(file_path):
    """
    Detect the format of a local data file
    using its file extension.
    """

    try:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        if not path.is_file():
            raise ValueError(
                f"Path is not a file: {file_path}"
            )

        extension = path.suffix.lower()

        file_format = SUPPORTED_FORMATS.get(extension)

        if file_format is None:
            raise ValueError(
                f"Unsupported file format: {extension}"
            )

        logger.info(
            f"Detected file format: {file_format}"
        )

        return file_format

    except Exception:
        logger.exception("File format detection failed.")
        raise
