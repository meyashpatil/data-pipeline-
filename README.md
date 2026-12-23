## Installation and Setup

### 1. Prerequisites

Before running this project, install:

- Python 3.11 (recommended and tested)
- Git
- Visual Studio Code (recommended)

**Note:** Python 3.11 is recommended for compatibility with PySpark 3.5.4.

### 2. Clone the Repository

```bash
git clone https://github.com/meyashpatil/data-pipeline-.git
cd data-pipeline-
```

### 3. Create a Virtual Environment

```bash
py -3.11 -m venv .venv
```

### 4. Activate the Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 6. Verify Dependencies

```bash
python -m pip check
```

### 7. Run the Data Pipeline

```bash
python main.py
```

### 8. Launch the Dashboard

```bash
python -m streamlit run src/reporting/dashboard.py
```

### Processing Engines

The project supports:

- Pandas
- Polars
- PySpark
- DuckDB

### Supported Data Sources

- CSV
- JSON
- API
- Kaggle datasets
- Database sources

### Storage Formats

- CSV
- Parquet
- DuckDB

**Note:** PySpark may display Windows Hadoop warnings about `winutils.exe`. These warnings are not necessarily errors if Spark processing completes successfully.


# Data Engineering Pipeline

## Project Overview
This project focuses on building a data engineering pipeline for processing, cleaning, transforming, analyzing, and storing large datasets.

## Technologies Used
- Python
- Pandas
- Polars
- PySpark
- DuckDB
- SQL
- Git and GitHub

## Project Modules

### 1. Data Ingestion
- CSV
- API
- Database
- Kaggle

### 2. Data Cleaning
- Missing values
- Duplicate records
- Data type handling
- Data validation

### 3. Data Processing
- Pandas
- Polars
- PySpark
- DuckDB

### 4. Data Transformation
- Aggregation
- Filtering
- Joins
- Feature engineering

### 5. Data Storage
- CSV
- Database
- Parquet

### 6. Data Analysis
- SQL analysis
- Data visualization

## Project Structure
- config: Configuration files
- src: Source code
- requirements.txt: Project dependencies
- README.md: Project documentation
- .gitignore: Files ignored by Git

## Project Goal
To develop a modular and scalable data engineering pipeline
that supports different data sources, processing engines,
and storage formats.
