from dataclasses import dataclass
from typing import Optional
from datetime import datetime
from decimal import Decimal

@dataclass
class Account:
    account_id: Optional[int]
    user_id: int
    account_number: str
    account_type: str
    balance: Decimal
    status: str = 'ACTIVE'
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
