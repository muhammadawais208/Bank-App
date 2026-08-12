import secrets
import string
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

# Initialize the PasswordHasher
ph = PasswordHasher()

def hash_password(password: str) -> str:
    """
    Hashes a password using Argon2id.
    """
    return ph.hash(password)

def verify_password(hashed_password: str, password: str) -> bool:
    """
    Verifies a password against an Argon2id hash.
    """
    try:
        return ph.verify(hashed_password, password)
    except VerifyMismatchError:
        return False
    except Exception:
        # Catch other potential exceptions (like malformed hash) safely
        return False

def generate_account_number() -> str:
    """
    Generates a secure random 10-digit account number.
    Uses secrets module for cryptographically secure random numbers.
    """
    # Generate a 10-digit number. Start with 1-9 to avoid leading zeros.
    first_digit = secrets.choice(string.digits[1:])
    rest_digits = ''.join(secrets.choice(string.digits) for _ in range(9))
    return first_digit + rest_digits

def generate_reference_code() -> str:
    """
    Generates a secure random 12-character alphanumeric reference code for transactions.
    """
    alphabet = string.ascii_uppercase + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(12))
