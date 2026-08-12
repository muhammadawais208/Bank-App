from typing import Optional, List
from models.user import User
from database.connection import Database
from utils.logger import get_logger

logger = get_logger("user_repository")

class UserRepository:
    
    @staticmethod
    def create(user: User) -> Optional[int]:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor()
            
            # Use parameterized query
            query = """
            INSERT INTO users (full_name, username, email, phone, password_hash, role, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            values = (user.full_name, user.username, user.email, user.phone, user.password_hash, user.role, user.status)
            cursor.execute(query, values)
            conn.commit()
            
            return cursor.lastrowid
        except Exception as e:
            if conn:
                conn.rollback()
            logger.error("Failed to create user.")
            raise e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def get_by_username(username: str) -> Optional[User]:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            query = "SELECT * FROM users WHERE username = %s LIMIT 1"
            cursor.execute(query, (username,))
            row = cursor.fetchone()
            
            if row:
                return User(**row)
            return None
        except Exception as e:
            logger.error("Failed to retrieve user by username.")
            raise e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def get_by_id(user_id: int) -> Optional[User]:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            query = "SELECT * FROM users WHERE user_id = %s LIMIT 1"
            cursor.execute(query, (user_id,))
            row = cursor.fetchone()
            
            if row:
                return User(**row)
            return None
        except Exception as e:
            logger.error("Failed to retrieve user by ID.")
            raise e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
            
    @staticmethod
    def get_by_email(email: str) -> Optional[User]:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            query = "SELECT * FROM users WHERE email = %s LIMIT 1"
            cursor.execute(query, (email,))
            row = cursor.fetchone()
            
            if row:
                return User(**row)
            return None
        except Exception as e:
            logger.error("Failed to retrieve user by email.")
            raise e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
            
    @staticmethod
    def update_password(user_id: int, new_password_hash: str) -> bool:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor()
            
            query = "UPDATE users SET password_hash = %s WHERE user_id = %s"
            cursor.execute(query, (new_password_hash, user_id))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            if conn: conn.rollback()
            logger.error("Failed to update password.")
            raise e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def update_status(user_id: int, new_status: str) -> bool:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor()
            
            query = "UPDATE users SET status = %s WHERE user_id = %s"
            cursor.execute(query, (new_status, user_id))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            if conn: conn.rollback()
            logger.error("Failed to update user status.")
            raise e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def log_login_attempt(username: str, successful: bool, ip_address: str = None):
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor()
            
            query = "INSERT INTO login_attempts (username, success, ip_address) VALUES (%s, %s, %s)"
            cursor.execute(query, (username, successful, ip_address))
            conn.commit()
        except Exception as e:
            if conn: conn.rollback()
            logger.error(f"Failed to log login attempt: {e}")
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def get_recent_failed_attempts(username: str, minutes: int) -> int:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor()
            
            # Count failed attempts since the last successful attempt within the time window
            # First find the last successful login time
            query_success = "SELECT attempt_time FROM login_attempts WHERE username = %s AND success = TRUE ORDER BY attempt_time DESC LIMIT 1"
            cursor.execute(query_success, (username,))
            success_row = cursor.fetchone()
            
            if success_row:
                last_success = success_row[0]
                # Count failures after last success and within lockout duration
                query = """
                SELECT COUNT(*) FROM login_attempts 
                WHERE username = %s 
                AND success = FALSE 
                AND attempt_time > %s
                AND attempt_time >= NOW() - INTERVAL %s MINUTE
                """
                cursor.execute(query, (username, last_success, minutes))
            else:
                # No successful logins ever, just count in time window
                query = """
                SELECT COUNT(*) FROM login_attempts 
                WHERE username = %s 
                AND success = FALSE 
                AND attempt_time >= NOW() - INTERVAL %s MINUTE
                """
                cursor.execute(query, (username, minutes))
                
            return cursor.fetchone()[0]
        except Exception as e:
            logger.error(f"Failed to get recent failed attempts: {e}")
            return 0
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
            
    @staticmethod
    def get_all_users() -> List[User]:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            query = "SELECT * FROM users ORDER BY created_at DESC"
            cursor.execute(query)
            rows = cursor.fetchall()
            
            return [User(**row) for row in rows]
        except Exception as e:
            logger.error("Failed to retrieve all users.")
            raise e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
