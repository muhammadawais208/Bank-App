from typing import List, Dict, Any, Optional
from database.connection import Database
from utils.logger import get_logger

logger = get_logger("audit_repository")

class AuditRepository:
    
    @staticmethod
    def log_action(user_id: Optional[int], action: str, details: str, ip_address: Optional[str] = None):
        """Logs an action to the audit_logs table."""
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor()
            
            query = """
            INSERT INTO audit_logs (user_id, action, details, ip_address)
            VALUES (%s, %s, %s, %s)
            """
            cursor.execute(query, (user_id, action, details, ip_address))
            conn.commit()
        except Exception as e:
            if conn: conn.rollback()
            # Do not re-raise, we don't want an audit failure to break the main application flow entirely,
            # but we log it as critical locally.
            logger.critical(f"Failed to write audit log: {action}")
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def get_all_logs(limit: int = 100) -> List[Dict[str, Any]]:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            query = """
            SELECT a.*, u.username 
            FROM audit_logs a 
            LEFT JOIN users u ON a.user_id = u.user_id 
            ORDER BY a.created_at DESC 
            LIMIT %s
            """
            cursor.execute(query, (limit,))
            return cursor.fetchall()
        except Exception as e:
            logger.error("Failed to fetch audit logs.")
            raise e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
