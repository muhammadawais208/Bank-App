from dataclasses import dataclass
from typing import Optional
from datetime import datetime
from decimal import Decimal

@dataclass
class Transaction:
    transaction_id: Optional[int]
    account_id: int
    transaction_type: str
    amount: Decimal
    balance_after: Decimal
    reference_code: str
    description: Optional[str]
    created_at: Optional[datetime] = None

@dataclass
class Transfer:
    transfer_id: Optional[int]
    sender_account_id: int
    receiver_account_id: int
    amount: Decimal
    reference_code: str
    status: str = 'COMPLETED'
    created_at: Optional[datetime] = None
