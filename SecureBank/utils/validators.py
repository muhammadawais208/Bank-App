import re
from decimal import Decimal, InvalidOperation

def is_valid_email(email: str) -> bool:
    """Validates email format."""
    if not email or len(email) > 255:
        return False
    # Standard email regex
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(pattern, email) is not None

def is_valid_phone(phone: str) -> bool:
    """Validates phone format (basic check for digits and length)."""
    if not phone or len(phone) > 20:
        return False
    # Allow optional leading plus, followed by digits
    pattern = r"^\+?\d{7,15}$"
    return re.match(pattern, phone.replace("-", "").replace(" ", "")) is not None

def is_valid_username(username: str) -> bool:
    """Validates username (alphanumeric and underscores, 3-20 chars)."""
    if not username:
        return False
    pattern = r"^[a-zA-Z0-9_]{3,20}$"
    return re.match(pattern, username) is not None

def is_valid_password(password: str) -> tuple[bool, str]:
    """Validates password strength."""
    if not password or len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not any(c.isupper() for c in password):
        return False, "Password must contain at least one uppercase letter."
    if not any(c.islower() for c in password):
        return False, "Password must contain at least one lowercase letter."
    if not any(c.isdigit() for c in password):
        return False, "Password must contain at least one digit."
    return True, "Valid"

def is_valid_amount(amount_str: str) -> tuple[bool, Decimal, str]:
    """
    Validates a monetary amount.
    Returns (is_valid, decimal_value, error_message).
    """
    try:
        amount = Decimal(amount_str)
        if amount <= 0:
            return False, Decimal('0.00'), "Amount must be greater than zero."
        
        # Check for maximum sensible amount (e.g., 1 billion) to prevent overflow
        if amount > Decimal('1000000000.00'):
            return False, Decimal('0.00'), "Amount exceeds maximum allowed limit."
            
        # Check for more than 2 decimal places
        if amount.as_tuple().exponent < -2:
            return False, Decimal('0.00'), "Amount cannot have more than 2 decimal places."
            
        return True, amount, ""
    except (InvalidOperation, ValueError, TypeError):
        return False, Decimal('0.00'), "Invalid amount format."
