import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    # Database Settings
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", "3306"))
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME = os.getenv("DB_NAME", "secure_bank")

    # Security Settings
    MAX_LOGIN_ATTEMPTS = 5
    LOCKOUT_DURATION_MINUTES = 15
    SESSION_TIMEOUT_MINUTES = 10
    
    # Argon2 Settings (can be tuned for performance/security trade-off)
    # Using argon2-cffi defaults, but could explicitly set here if needed
    
    # Application Info
    APP_NAME = "SecureBank"
    APP_VERSION = "1.0.0"
