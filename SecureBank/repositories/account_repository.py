from typing import Optional, List
from decimal import Decimal
from models.account import Account
from database.connection import Database
from utils.logger import get_logger

logger = get_logger("account_repository")

class AccountRepository:
    
    @staticmethod
    def create(account: Account) -> Optional[int]:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor()
            
            query = """
            INSERT INTO accounts (user_id, account_number, account_type, balance, status)
            VALUES (%s, %s, %s, %s, %s)
            """
            values = (account.user_id, account.account_number, account.account_type, account.balance, account.status)
            cursor.execute(query, values)
            conn.commit()
            
            return cursor.lastrowid
        except Exception as e:
            if conn: conn.rollback()
            logger.error("Failed to create account.")
            raise e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def get_by_user_id(user_id: int) -> Optional[Account]:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            query = "SELECT * FROM accounts WHERE user_id = %s LIMIT 1"
            cursor.execute(query, (user_id,))
            row = cursor.fetchone()
            
            if row:
                return Account(**row)
            return None
        except Exception as e:
            logger.error("Failed to retrieve account by user_id.")
            raise e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()

    @staticmethod
    def get_by_account_number(account_number: str) -> Optional[Account]:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            query = "SELECT * FROM accounts WHERE account_number = %s LIMIT 1"
            cursor.execute(query, (account_number,))
            row = cursor.fetchone()
            
            if row:
                return Account(**row)
            return None
        except Exception as e:
            logger.error("Failed to retrieve account by account_number.")
            raise e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
            
    @staticmethod
    def update_balance(account_id: int, new_balance: Decimal, conn=None) -> bool:
        """
        Updates balance. Uses an existing connection if provided (for transactions).
        """
        should_close = False
        if not conn:
            conn = Database.get_connection()
            should_close = True
            
        cursor = None
        try:
            cursor = conn.cursor()
            
            query = "UPDATE accounts SET balance = %s WHERE account_id = %s"
            cursor.execute(query, (new_balance, account_id))
            
            if should_close:
                conn.commit()
                
            return cursor.rowcount > 0
        except Exception as e:
            if should_close and conn:
                conn.rollback()
            logger.error("Failed to update account balance.")
            raise e
        finally:
            if cursor: cursor.close()
            if should_close and conn:
                conn.close()
