import json
from pathlib import Path
from datetime import datetime

from src.utils.logger import setup_logger

logger = setup_logger("report_generator")

PROJECT_ROOT = Path(__file__).resolve().parents[2]
REPORTS_DIR = PROJECT_ROOT / "reports"


def generate_pipeline_report(
    source_name,
    source_records,
    cleaned_records,
    final_records,
    bronze_path,
    silver_path,
    gold_path,
    validation_results
):
    try:
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)

        report = {
            "pipeline_status": "SUCCESS",
            "generated_at": datetime.now().isoformat(timespec="seconds"),
            "source": source_name,
            "record_counts": {
                "source": source_records,
                "cleaned": cleaned_records,
                "final": final_records
            },
            "data_quality": validation_results,
            "output_files": {
                "bronze": str(bronze_path),
                "silver": str(silver_path),
                "gold": str(gold_path)
            }
        }

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_path = REPORTS_DIR / f"{source_name}_report_{timestamp}.json"

        with open(report_path, "w", encoding="utf-8") as file:
            json.dump(report, file, indent=4, default=str)

        logger.info(f"Pipeline report generated: {report_path}")

        return report_path

    except Exception:
        logger.exception("Failed to generate pipeline report.")
        raise