
from src.ingestion.kaggle_source import ingest_kaggle_dataset

# Kaggle dataset to download
dataset_slug = "uciml/iris"

# Download dataset into data/raw/
downloaded_files = ingest_kaggle_dataset(dataset_slug)

print("\nKaggle Ingestion Successful!")
print("\nDownloaded Files:")

for file in downloaded_files:
    print(file)
