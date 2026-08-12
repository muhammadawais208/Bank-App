import mysql.connector
from mysql.connector import pooling
from mysql.connector.errors import Error
from config.settings import Config
from utils.logger import get_logger

logger = get_logger("database")

class Database:
    _pool = None

    @classmethod
    def initialize_pool(cls):
        """Initializes the MySQL connection pool."""
        try:
            if cls._pool is None:
                cls._pool = mysql.connector.pooling.MySQLConnectionPool(
                    pool_name="secure_bank_pool",
                    pool_size=5,
                    pool_reset_session=True,
                    host=Config.DB_HOST,
                    port=Config.DB_PORT,
                    database=Config.DB_NAME,
                    user=Config.DB_USER,
                    password=Config.DB_PASSWORD
                )
                logger.info("Database connection pool initialized successfully.")
        except Error as e:
            # We do NOT log the raw error directly to avoid credential leakage if any exist in the error
            logger.error("Failed to initialize database connection pool.")
            raise Exception("Database initialization failed.")

    @classmethod
    def get_connection(cls):
        """Retrieves a connection from the pool."""
        if cls._pool is None:
            cls.initialize_pool()
        try:
            return cls._pool.get_connection()
        except Error as e:
            logger.error("Failed to get connection from pool.")
            raise Exception("Database connection unavailable.")
