
import json
from pathlib import Path

import streamlit as st

from main import run_pipeline


PROJECT_ROOT = Path(__file__).resolve().parents[2]
REPORTS_DIR = PROJECT_ROOT / "reports"
UPLOAD_DIR = PROJECT_ROOT / "data" / "raw" / "dashboard_uploads"

st.set_page_config(
    page_title="Data Engineering Pipeline Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Data Engineering Pipeline Dashboard")
st.write(
    "Upload a dataset, choose a processing engine, "
    "and run your complete data pipeline."
)

# --------------------------------------------------
# 1. FILE UPLOAD
# --------------------------------------------------

st.header("1. Upload Your Dataset")

uploaded_file = st.file_uploader(
    "Choose a data file",
    type=["csv", "json", "xlsx", "xls", "parquet"]
)

# --------------------------------------------------
# 2. PROCESSING ENGINE
# --------------------------------------------------

st.header("2. Select Processing Engine")

engine_options = {
    "Pandas": "pandas",
    "Polars": "polars",
    "PySpark": "pyspark",
    "DuckDB": "duckdb"
}

selected_engine_label = st.selectbox(
    "Choose the engine for processing",
    list(engine_options.keys())
)

selected_engine = engine_options[selected_engine_label]

st.info(f"Selected engine: {selected_engine_label}")

# --------------------------------------------------
# 3. RUN PIPELINE
# --------------------------------------------------

st.header("3. Run Pipeline")

if st.button(
    "🚀 Run Complete Pipeline",
    type="primary",
    disabled=uploaded_file is None
):

    try:
        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

        uploaded_path = UPLOAD_DIR / Path(uploaded_file.name).name

        with open(uploaded_path, "wb") as file:
            file.write(uploaded_file.getbuffer())

        with st.spinner(
            f"Running pipeline using {selected_engine_label}..."
        ):

            result_data = run_pipeline(
                source_path_override=uploaded_path,
                engine_override=selected_engine
            )

        st.session_state["pipeline_result"] = result_data
        st.session_state["pipeline_engine"] = selected_engine_label
        st.session_state["pipeline_source"] = uploaded_file.name

        st.success("Pipeline completed successfully!")

    except Exception as error:
        st.error(f"Pipeline failed: {error}")
        st.exception(error)

# --------------------------------------------------
# 4. DISPLAY PROCESSED DATA
# --------------------------------------------------

if "pipeline_result" in st.session_state:

    result_data = st.session_state["pipeline_result"]

    st.divider()
    st.header("Pipeline Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Final Records", len(result_data))
    col2.metric("Total Columns", len(result_data.columns))
    col3.metric(
        "Processing Engine",
        st.session_state["pipeline_engine"]
    )

    st.write("**Uploaded file:**", st.session_state["pipeline_source"])

    st.subheader("Processed Data Preview")

    st.dataframe(
        result_data.head(100),
        use_container_width=True
    )

    csv_data = result_data.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Processed CSV",
        data=csv_data,
        file_name="processed_data.csv",
        mime="text/csv"
    )

# --------------------------------------------------
# 5. LATEST PIPELINE REPORT
# --------------------------------------------------

st.divider()
st.header("Pipeline Report")

report_files = sorted(
    REPORTS_DIR.glob("*_report_*.json"),
    key=lambda path: path.stat().st_mtime,
    reverse=True
)

if report_files:

    with open(report_files[0], "r", encoding="utf-8") as file:
        report = json.load(file)

    record_counts = report.get("record_counts", {})

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Source Records",
        record_counts.get("source", 0)
    )

    col2.metric(
        "Cleaned Records",
        record_counts.get("cleaned", 0)
    )

    col3.metric(
        "Final Records",
        record_counts.get("final", 0)
    )

    st.subheader("Execution Status")

    status = report.get("pipeline_status", "Unknown")

    if str(status).lower() in ["success", "completed", "completed successfully"]:
        st.success(status)
    else:
        st.info(status)

    st.write("**Source:**", report.get("source", "Not available"))
    st.write("**Generated at:**", report.get("generated_at", "Not available"))

    st.subheader("Data Quality Results")
    st.json(report.get("data_quality", {}))

    st.subheader("Pipeline Output Files")
    st.json(report.get("output_files", {}))

    with open(report_files[0], "rb") as file:
        st.download_button(
            label="⬇️ Download Pipeline Report",
            data=file.read(),
            file_name=report_files[0].name,
            mime="application/json"
        )

else:
    st.info("No pipeline report found yet. Upload a dataset and run the pipeline.")

# --------------------------------------------------
# 6. GENERIC VISUALIZATION
# --------------------------------------------------

st.divider()
st.header("Data Visualizations")

record_charts = sorted(
    REPORTS_DIR.glob("record_count_*.png"),
    key=lambda path: path.stat().st_mtime,
    reverse=True
)

if record_charts:

    st.subheader("Record Count Analysis")

    st.image(
        str(record_charts[0]),
        use_container_width=True
    )

else:
    st.info("Record count chart will appear after a pipeline run.")

st.divider()

st.caption(
    "DATA ENGINEERING PIPELINE | Upload • Process • Analyze • Report"
)
