from typing import Optional, List
from models.account import Account
from repositories.account_repository import AccountRepository
from repositories.transaction_repository import TransactionRepository
from models.transaction import Transaction

class AccountService:
    
    @staticmethod
    def get_user_account(user_id: int) -> Optional[Account]:
        """Gets the primary account for a user."""
        return AccountRepository.get_by_user_id(user_id)
        
    @staticmethod
    def get_account_history(user_id: int) -> List[Transaction]:
        """Gets transaction history for a user, verifying ownership."""
        account = AccountRepository.get_by_user_id(user_id)
        if not account:
            return []
        return TransactionRepository.get_transactions_by_account(account.account_id)
