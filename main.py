
from pathlib import Path

from src.utils.config_loader import load_config
from src.utils.logger import setup_logger

from pipelines.ingestion_pipeline import run_ingestion
from pipelines.bronze_pipeline import save_to_bronze
from pipelines.silver_pipeline import run_silver
from pipelines.transformation_pipeline import run_transformation
from pipelines.processing_pipeline import run_processing
from pipelines.gold_pipeline import run_gold

from src.reporting.report_generator import generate_pipeline_report
from src.reporting.visualization import generate_record_count_chart

from src.analysis.data_profiler import profile_data
from src.ingestion.file_detector import detect_file_format


logger = setup_logger("main_pipeline")


def run_pipeline(source_path_override=None, engine_override=None):

    try:
        logger.info("========== DATA PIPELINE STARTED ==========")

        # 1. LOAD CONFIGURATION
        logger.info("STEP 1: Loading Configuration")

        config = load_config()

        source_config = config["source"]
        storage_config = config["storage"]

        # Dashboard upload takes priority over config source.
        if source_path_override:
            source_type = "local"
            file_path = str(source_path_override)
        else:
            source_type = source_config["type"]
            file_path = source_config.get("file_path")

        output_format = storage_config.get("format", "parquet")

        # 2. DATA INGESTION
        logger.info("STEP 2: Data Ingestion")

        if source_type == "local":

            if not file_path:
                raise ValueError(
                    "Local file path is missing in config.yaml"
                )

            detected_format = detect_file_format(file_path)

            logger.info(
                f"Automatically detected format: {detected_format}"
            )

            data = run_ingestion(
                detected_format,
                file_path=file_path
            )

            source_name = Path(file_path).stem

        elif source_type == "api":

            data = run_ingestion(
                "api",
                api_url=source_config["api_url"]
            )

            source_name = source_config.get("name") or "api_data"

        elif source_type == "database":

            data = run_ingestion(
                "database",
                db_path=source_config["db_path"],
                query=source_config["query"]
            )

            source_name = source_config.get("name") or "database_data"

        elif source_type == "kaggle":

            downloaded_files = run_ingestion(
                "kaggle",
                dataset_slug=source_config["dataset_slug"],
                destination=source_config.get(
                    "destination", "data/raw"
                )
            )

            supported_extensions = [
                ".csv",
                ".json",
                ".xlsx",
                ".xls",
                ".parquet"
            ]

            supported_files = [
                file for file in downloaded_files
                if file.is_file()
                and file.suffix.lower() in supported_extensions
            ]

            if len(supported_files) != 1:
                raise ValueError(
                    "Kaggle dataset must contain exactly one "
                    "supported data file. "
                    f"Found: {len(supported_files)}"
                )

            downloaded_file = supported_files[0]

            detected_format = detect_file_format(downloaded_file)

            logger.info(
                f"Kaggle file format detected: {detected_format}"
            )

            data = run_ingestion(
                detected_format,
                file_path=str(downloaded_file)
            )

            source_name = Path(
                source_config["dataset_slug"]
            ).name

        else:

            raise ValueError(
                f"Unsupported source type: {source_type}"
            )

        # Validate ingestion result
        if data is None or data.empty:
            raise ValueError(
                "Ingestion returned an empty dataset."
            )

        logger.info(f"Source name: {source_name}")
        logger.info(f"Records ingested: {len(data)}")
        logger.info(f"Columns detected: {len(data.columns)}")

        # 3. AUTOMATIC DATA PROFILING
        logger.info("STEP 3: Automatic Data Profiling")

        data_profile = profile_data(data)

        logger.info(
            f"Dataset rows: {data_profile['row_count']}"
        )

        logger.info(
            f"Dataset columns: {data_profile['column_count']}"
        )

        logger.info(
            f"Duplicate records: {data_profile['duplicate_count']}"
        )

        for column in data_profile["columns"]:
            logger.info(
                f"Column: {column['name']} | "
                f"Type: {column['detected_type']} | "
                f"Missing: {column['missing_count']} | "
                f"Unique: {column['unique_count']}"
            )

        # 4. BRONZE LAYER
        logger.info("STEP 4: Bronze Layer")

        bronze_path = save_to_bronze(
            data,
            source_name,
            file_format=output_format
        )

        # 5. SILVER LAYER
        logger.info("STEP 5: Silver Layer")

        silver_path, validation_results, cleaned_data = run_silver(
            data,
            source_name,
            file_format=output_format,
            cleaning_config=config.get("cleaning", {})
        )

        logger.info(
            f"Silver validation: {validation_results['is_valid']}"
        )

        # 6. TRANSFORMATION LAYER
        logger.info("STEP 6: Transformation Layer")

        transformation_config = config.get("transformation", {})

        if transformation_config.get("enabled", False):

            logger.info("Transformations are enabled.")

            transformed_data = run_transformation(
                cleaned_data,
                transformation_config.get("steps", [])
            )

        else:

            logger.info(
                "Transformations are disabled. "
                "Keeping cleaned data unchanged."
            )

            transformed_data = cleaned_data.copy()

        logger.info(
            f"Transformation completed. "
            f"Records: {len(transformed_data)}, "
            f"Columns: {len(transformed_data.columns)}"
        )

        # 7. PROCESSING LAYER
        logger.info("STEP 7: Processing Layer")

        processing_config = config.get("processing", {})

        selected_engine = (
            engine_override
            or processing_config.get("engine", "pandas")
        )

        logger.info(f"Selected processing engine: {selected_engine}")

        processed_data = run_processing(
            transformed_data,
            engine=selected_engine,
            operation="copy"
        )

        # 8. GOLD LAYER
        logger.info("STEP 8: Gold Layer")

        gold_path = run_gold(
            processed_data,
            dataset_name=f"{source_name}_analytics",
            file_format=output_format
        )

        # 9. PIPELINE REPORT
        logger.info("STEP 9: Reporting")

        report_path = generate_pipeline_report(
            source_name=source_name,
            source_records=len(data),
            cleaned_records=len(cleaned_data),
            final_records=len(processed_data),
            bronze_path=bronze_path,
            silver_path=silver_path,
            gold_path=gold_path,
            validation_results=validation_results
        )

        # 10. GENERIC VISUALIZATION
        logger.info("STEP 10: Visualization")

        record_chart = generate_record_count_chart(
            source_records=len(data),
            cleaned_records=len(cleaned_data),
            final_records=len(processed_data)
        )

        # 11. FINAL RESULTS
        logger.info("========== DATA PIPELINE COMPLETED ==========")

        print("\nDATA PIPELINE COMPLETED SUCCESSFULLY")
        print("------------------------------------")

        print("Source:", source_name)
        print("Engine:", selected_engine)
        print("Records:", len(data))
        print("Cleaned records:", len(cleaned_data))
        print("Final records:", len(processed_data))

        print("Bronze output:", bronze_path)
        print("Silver output:", silver_path)
        print("Gold output:", gold_path)

        print("Pipeline report:", report_path)
        print("Record count chart:", record_chart)

        return processed_data

    except Exception:
        logger.exception("DATA PIPELINE FAILED")
        raise


if __name__ == "__main__":
    run_pipeline()
