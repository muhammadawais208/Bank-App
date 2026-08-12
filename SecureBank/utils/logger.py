import logging
import os
from logging.handlers import RotatingFileHandler

# Ensure logs directory exists
os.makedirs("logs", exist_ok=True)

# Configure the root logger
logger = logging.getLogger("SecureBank")
logger.setLevel(logging.INFO)

# Create a rotating file handler (max 5 MB per file, keep 3 backups)
file_handler = RotatingFileHandler(
    "logs/app.log", maxBytes=5*1024*1024, backupCount=3
)
file_handler.setLevel(logging.INFO)

# Create a formatter
formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
file_handler.setFormatter(formatter)

# Add the handler to the logger
if not logger.handlers:
    logger.addHandler(file_handler)

def get_logger(module_name: str):
    """
    Returns a configured logger for the specific module.
    """
    return logging.getLogger(f"SecureBank.{module_name}")
