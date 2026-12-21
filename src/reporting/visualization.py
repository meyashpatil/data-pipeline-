
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime

import pandas as pd

from src.utils.logger import setup_logger

logger = setup_logger("visualization")

PROJECT_ROOT = Path(__file__).resolve().parents[2]
REPORTS_DIR = PROJECT_ROOT / "reports"


def generate_record_count_chart(
    source_records,
    cleaned_records,
    final_records
):
    try:
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)

        stages = ["Source", "Cleaned", "Final"]
        counts = [
            source_records,
            cleaned_records,
            final_records
        ]

        plt.figure(figsize=(8, 5))
        plt.bar(stages, counts)
        plt.title("Pipeline Record Count Summary")
        plt.xlabel("Pipeline Stage")
        plt.ylabel("Number of Records")
        plt.tight_layout()

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        chart_path = REPORTS_DIR / f"record_count_{timestamp}.png"

        plt.savefig(chart_path)
        plt.close()

        logger.info(f"Record count chart saved: {chart_path}")
        return chart_path

    except Exception:
        logger.exception("Failed to generate record count chart.")
        plt.close()
        raise


def generate_species_chart(
    data,
    category_column="species",
    value_column="petal_area"
):
    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        if category_column not in data.columns:
            raise ValueError(
                f"Column '{category_column}' not found."
            )

        if value_column not in data.columns:
            raise ValueError(
                f"Column '{value_column}' not found."
            )

        REPORTS_DIR.mkdir(parents=True, exist_ok=True)

        plt.figure(figsize=(9, 5))
        plt.bar(
            data[category_column].astype(str),
            data[value_column]
        )

        plt.title(f"{value_column} by {category_column}")
        plt.xlabel(category_column)
        plt.ylabel(value_column)
        plt.xticks(rotation=15)
        plt.tight_layout()

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        chart_path = REPORTS_DIR / f"species_analysis_{timestamp}.png"

        plt.savefig(chart_path)
        plt.close()

        logger.info(f"Species chart saved: {chart_path}")
        return chart_path

    except Exception:
        logger.exception("Failed to generate species chart.")
        plt.close()
        raise
