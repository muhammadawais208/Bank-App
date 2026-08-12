from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class User:
    user_id: Optional[int]
    full_name: str
    username: str
    email: str
    phone: str
    password_hash: str
    role: str = 'CUSTOMER'
    status: str = 'ACTIVE'
    failed_login_attempts: int = 0
    locked_until: Optional[datetime] = None
    last_login: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
