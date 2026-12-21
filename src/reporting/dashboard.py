
import json
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[2]
REPORTS_DIR = PROJECT_ROOT / "reports"

st.set_page_config(
    page_title="Data Engineering Pipeline Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Data Engineering Pipeline Dashboard")
st.write("Monitor your data pipeline results and analytics.")

# Find the latest JSON report
report_files = sorted(
    REPORTS_DIR.glob("*_report_*.json"),
    key=lambda path: path.stat().st_mtime,
    reverse=True
)

if not report_files:
    st.warning("No pipeline report found. Run main.py first.")
    st.stop()

with open(report_files[0], "r", encoding="utf-8") as file:
    report = json.load(file)

# Pipeline information
st.header("Pipeline Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Source Records",
    report["record_counts"]["source"]
)

col2.metric(
    "Cleaned Records",
    report["record_counts"]["cleaned"]
)

col3.metric(
    "Final Records",
    report["record_counts"]["final"]
)

st.divider()

# Pipeline status
st.subheader("Execution Status")

st.success(report["pipeline_status"])
st.write("Source:", report["source"])
st.write("Generated at:", report["generated_at"])

# Data quality
st.subheader("Data Quality Results")
st.json(report["data_quality"])

# Output files
st.subheader("Pipeline Output Files")
st.json(report["output_files"])

# Charts
st.header("Data Visualizations")

record_charts = sorted(
    REPORTS_DIR.glob("record_count_*.png"),
    key=lambda path: path.stat().st_mtime,
    reverse=True
)

species_charts = sorted(
    REPORTS_DIR.glob("species_analysis_*.png"),
    key=lambda path: path.stat().st_mtime,
    reverse=True
)

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Record Count Analysis")
    if record_charts:
        st.image(str(record_charts[0]), use_container_width=True)
    else:
        st.info("Record count chart not found.")

with chart_col2:
    st.subheader("Species Analysis")
    if species_charts:
        st.image(str(species_charts[0]), use_container_width=True)
    else:
        st.info("Species analysis chart not found.")

st.divider()
st.caption("DATA ENGINEERING PIPELINE | Dashboard")
