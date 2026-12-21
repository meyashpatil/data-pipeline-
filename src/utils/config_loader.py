
import yaml
from pathlib import Path


# Find the main project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]


def load_config():

    # Locate the YAML configuration file
    config_path = PROJECT_ROOT / "config" / "config.yaml"

    # Check whether the file exists
    if not config_path.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {config_path}"
        )

    # Read the configuration
    with open(config_path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    print("Configuration loaded successfully!")

    return config
