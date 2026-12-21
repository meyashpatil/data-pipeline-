
from src.utils.logger import setup_logger

print("Logger module imported successfully")

logger = setup_logger()

logger.info("Data pipeline started")
logger.info("Configuration loaded successfully")
logger.warning("This is a sample warning")
logger.error("This is a sample error")

print("Logger test completed!")
