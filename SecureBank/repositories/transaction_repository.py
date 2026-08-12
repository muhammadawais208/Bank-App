from typing import List, Optional
from decimal import Decimal
from models.transaction import Transaction, Transfer
from database.connection import Database
from utils.logger import get_logger

logger = get_logger("transaction_repository")

class TransactionRepository:
    
    @staticmethod
    def create_transaction(transaction: Transaction, conn=None) -> Optional[int]:
        """
        Creates a transaction. Can use an existing connection (for atomic transfers).
        """
        should_close = False
        if not conn:
            conn = Database.get_connection()
            should_close = True
            
        cursor = None
        try:
            cursor = conn.cursor()
            
            query = """
            INSERT INTO transactions (account_id, transaction_type, amount, balance_after, reference_code, description)
            VALUES (%s, %s, %s, %s, %s, %s)
            """
            values = (
                transaction.account_id, 
                transaction.transaction_type, 
                transaction.amount, 
                transaction.balance_after, 
                transaction.reference_code,
                transaction.description
            )
            cursor.execute(query, values)
            
            if should_close:
                conn.commit()
                
            return cursor.lastrowid
        except Exception as e:
            if should_close and conn:
                conn.rollback()
            logger.error("Failed to create transaction.")
            raise e
        finally:
            if cursor: cursor.close()
            if should_close and conn:
                conn.close()

    @staticmethod
    def create_transfer_record(transfer: Transfer, conn=None) -> Optional[int]:
        """
        Creates a transfer record. Should be used within an existing transaction connection.
        """
        should_close = False
        if not conn:
            conn = Database.get_connection()
            should_close = True
            
        cursor = None
        try:
            cursor = conn.cursor()
            
            query = """
            INSERT INTO transfers (sender_account_id, receiver_account_id, amount, reference_code, status)
            VALUES (%s, %s, %s, %s, %s)
            """
            values = (
                transfer.sender_account_id,
                transfer.receiver_account_id,
                transfer.amount,
                transfer.reference_code,
                transfer.status
            )
            cursor.execute(query, values)
            
            if should_close:
                conn.commit()
                
            return cursor.lastrowid
        except Exception as e:
            if should_close and conn:
                conn.rollback()
            logger.error("Failed to create transfer record.")
            raise e
        finally:
            if cursor: cursor.close()
            if should_close and conn:
                conn.close()

    @staticmethod
    def get_transactions_by_account(account_id: int, limit: int = 50) -> List[Transaction]:
        conn = None
        cursor = None
        try:
            conn = Database.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            query = """
            SELECT * FROM transactions 
            WHERE account_id = %s 
            ORDER BY created_at DESC 
            LIMIT %s
            """
            cursor.execute(query, (account_id, limit))
            rows = cursor.fetchall()
            
            return [Transaction(**row) for row in rows]
        except Exception as e:
            logger.error("Failed to fetch transactions by account.")
            raise e
        finally:
            if cursor: cursor.close()
            if conn: conn.close()
