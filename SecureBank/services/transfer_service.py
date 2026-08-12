from typing import Tuple
from decimal import Decimal
from repositories.account_repository import AccountRepository
from repositories.transaction_repository import TransactionRepository
from repositories.audit_repository import AuditRepository
from models.transaction import Transaction, Transfer
from utils.validators import is_valid_amount
from utils.security import generate_reference_code
from database.connection import Database
from utils.logger import get_logger

logger = get_logger("transfer_service")

class TransferService:

    @staticmethod
    def deposit(user_id: int, amount_str: str) -> Tuple[bool, str]:
        """Handles deposits."""
        is_valid, amount, error_msg = is_valid_amount(amount_str)
        if not is_valid:
            return False, error_msg
            
        account = AccountRepository.get_by_user_id(user_id)
        if not account:
            return False, "Account not found."
            
        if account.status != 'ACTIVE':
            return False, "Account is not active."
            
        conn = None
        try:
            conn = Database.get_connection()
            conn.start_transaction()
            
            # Since we didn't implement SELECT ... FOR UPDATE in AccountRepository,
            # we will do a simple update but it's better to fetch and lock. 
            # For simplicity and given the constraint, we will do the logic inside a transaction.
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT balance, status FROM accounts WHERE account_id = %s FOR UPDATE", (account.account_id,))
            row = cursor.fetchone()
            
            if not row or row['status'] != 'ACTIVE':
                conn.rollback()
                return False, "Account is unavailable or inactive."
                
            current_balance = Decimal(row['balance'])
            new_balance = current_balance + amount
            
            # Update balance
            AccountRepository.update_balance(account.account_id, new_balance, conn)
            
            # Create transaction record
            ref_code = "DEP-" + generate_reference_code()
            txn = Transaction(
                transaction_id=None,
                account_id=account.account_id,
                transaction_type='DEPOSIT',
                amount=amount,
                balance_after=new_balance,
                reference_code=ref_code,
                description="ATM Deposit"
            )
            TransactionRepository.create_transaction(txn, conn)
            
            conn.commit()
            AuditRepository.log_action(user_id, "DEPOSIT", f"Deposited {amount}")
            return True, "Deposit successful."
        except Exception as e:
            if conn: conn.rollback()
            logger.error("Deposit failed due to internal error.")
            return False, "Unable to complete the deposit. Please try again."
        finally:
            if conn: conn.close()

    @staticmethod
    def withdraw(user_id: int, amount_str: str) -> Tuple[bool, str]:
        """Handles withdrawals."""
        is_valid, amount, error_msg = is_valid_amount(amount_str)
        if not is_valid:
            return False, error_msg
            
        account = AccountRepository.get_by_user_id(user_id)
        if not account:
            return False, "Account not found."
            
        conn = None
        try:
            conn = Database.get_connection()
            conn.start_transaction()
            
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT balance, status FROM accounts WHERE account_id = %s FOR UPDATE", (account.account_id,))
            row = cursor.fetchone()
            
            if not row or row['status'] != 'ACTIVE':
                conn.rollback()
                return False, "Account is unavailable or inactive."
                
            current_balance = Decimal(row['balance'])
            if current_balance < amount:
                conn.rollback()
                return False, "Insufficient funds."
                
            new_balance = current_balance - amount
            
            # Update balance
            AccountRepository.update_balance(account.account_id, new_balance, conn)
            
            # Create transaction record
            ref_code = "WTH-" + generate_reference_code()
            txn = Transaction(
                transaction_id=None,
                account_id=account.account_id,
                transaction_type='WITHDRAWAL',
                amount=amount,
                balance_after=new_balance,
                reference_code=ref_code,
                description="ATM Withdrawal"
            )
            TransactionRepository.create_transaction(txn, conn)
            
            conn.commit()
            AuditRepository.log_action(user_id, "WITHDRAWAL", f"Withdrew {amount}")
            return True, "Withdrawal successful."
        except Exception as e:
            if conn: conn.rollback()
            logger.error("Withdrawal failed due to internal error.")
            return False, "Unable to complete the withdrawal. Please try again."
        finally:
            if conn: conn.close()

    @staticmethod
    def transfer(sender_user_id: int, receiver_account_number: str, amount_str: str) -> Tuple[bool, str]:
        """Handles transfers securely using database transactions."""
        is_valid, amount, error_msg = is_valid_amount(amount_str)
        if not is_valid:
            return False, error_msg
            
        sender_account = AccountRepository.get_by_user_id(sender_user_id)
        if not sender_account:
            return False, "Your account could not be verified."
            
        if sender_account.account_number == receiver_account_number:
            return False, "Cannot transfer to the same account."
            
        receiver_account = AccountRepository.get_by_account_number(receiver_account_number)
        if not receiver_account:
            return False, "Receiver account not found."
            
        conn = None
        try:
            conn = Database.get_connection()
            conn.start_transaction()
            
            # Lock both rows consistently to avoid deadlocks. Always lock lower ID first.
            ids = sorted([sender_account.account_id, receiver_account.account_id])
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT account_id, balance, status FROM accounts WHERE account_id = %s FOR UPDATE", (ids[0],))
            row1 = cursor.fetchone()
            cursor.execute("SELECT account_id, balance, status FROM accounts WHERE account_id = %s FOR UPDATE", (ids[1],))
            row2 = cursor.fetchone()
            
            # Reassign rows to sender and receiver
            sender_row = row1 if row1['account_id'] == sender_account.account_id else row2
            receiver_row = row1 if row1['account_id'] == receiver_account.account_id else row2
            
            if sender_row['status'] != 'ACTIVE' or receiver_row['status'] != 'ACTIVE':
                conn.rollback()
                return False, "One of the accounts is inactive."
                
            sender_balance = Decimal(sender_row['balance'])
            receiver_balance = Decimal(receiver_row['balance'])
            
            if sender_balance < amount:
                conn.rollback()
                return False, "Insufficient funds."
                
            new_sender_balance = sender_balance - amount
            new_receiver_balance = receiver_balance + amount
            
            # Update balances
            AccountRepository.update_balance(sender_account.account_id, new_sender_balance, conn)
            AccountRepository.update_balance(receiver_account.account_id, new_receiver_balance, conn)
            
            ref_code = "TRF-" + generate_reference_code()
            
            # Transaction for sender
            txn_out = Transaction(
                transaction_id=None,
                account_id=sender_account.account_id,
                transaction_type='TRANSFER_OUT',
                amount=amount,
                balance_after=new_sender_balance,
                reference_code=ref_code,
                description=f"Transfer to {receiver_account_number}"
            )
            TransactionRepository.create_transaction(txn_out, conn)
            
            # Transaction for receiver
            txn_in = Transaction(
                transaction_id=None,
                account_id=receiver_account.account_id,
                transaction_type='TRANSFER_IN',
                amount=amount,
                balance_after=new_receiver_balance,
                reference_code=ref_code,
                description=f"Transfer from {sender_account.account_number}"
            )
            TransactionRepository.create_transaction(txn_in, conn)
            
            # Transfer record
            transfer = Transfer(
                transfer_id=None,
                sender_account_id=sender_account.account_id,
                receiver_account_id=receiver_account.account_id,
                amount=amount,
                reference_code=ref_code,
                status='COMPLETED'
            )
            TransactionRepository.create_transfer_record(transfer, conn)
            
            conn.commit()
            AuditRepository.log_action(sender_user_id, "TRANSFER", f"Transferred {amount} to {receiver_account_number}")
            
            # Log for receiver if user_id is known
            AuditRepository.log_action(receiver_account.user_id, "TRANSFER_RECEIVED", f"Received {amount} from {sender_account.account_number}")
            
            return True, "Transfer successful."
        except Exception as e:
            if conn: conn.rollback()
            logger.error(f"Transfer failed: {str(e)}")
            return False, "Unable to complete the transfer. Please try again."
        finally:
            if conn: conn.close()
