from typing import Optional, Tuple
from models.user import User
from models.account import Account
from repositories.user_repository import UserRepository
from repositories.account_repository import AccountRepository
from repositories.audit_repository import AuditRepository
from utils.security import hash_password, verify_password, generate_account_number
from utils.validators import is_valid_email, is_valid_phone, is_valid_username, is_valid_password
from config.settings import Config
from decimal import Decimal

class AuthService:
    
    @staticmethod
    def register_customer(full_name: str, username: str, email: str, phone: str, password: str, confirm_password: str) -> Tuple[bool, str]:
        """Registers a new customer and creates their initial checking account."""
        
        # Validation
        if not all([full_name, username, email, phone, password, confirm_password]):
            return False, "All fields are required."
            
        if password != confirm_password:
            return False, "Passwords do not match."
            
        if not is_valid_username(username):
            return False, "Invalid username format."
            
        if not is_valid_email(email):
            return False, "Invalid email format."
            
        if not is_valid_phone(phone):
            return False, "Invalid phone format."
            
        is_valid_pw, pw_msg = is_valid_password(password)
        if not is_valid_pw:
            return False, pw_msg

        # Check for duplicates
        if UserRepository.get_by_username(username):
            return False, "Username already exists."
            
        if UserRepository.get_by_email(email):
            return False, "Email already exists."
            
        # Hash password and create user
        hashed_pw = hash_password(password)
        user = User(
            user_id=None,
            full_name=full_name,
            username=username,
            email=email,
            phone=phone,
            password_hash=hashed_pw,
            role='CUSTOMER',
            status='ACTIVE'
        )
        
        try:
            user_id = UserRepository.create(user)
            if not user_id:
                return False, "Failed to create user account."
                
            # Create checking account
            acc_num = generate_account_number()
            # Ensure uniqueness just in case
            while AccountRepository.get_by_account_number(acc_num):
                acc_num = generate_account_number()
                
            account = Account(
                account_id=None,
                user_id=user_id,
                account_number=acc_num,
                account_type='CHECKING',
                balance=Decimal('0.00'),
                status='ACTIVE'
            )
            AccountRepository.create(account)
            
            AuditRepository.log_action(user_id, "REGISTER", f"Registered new customer {username}")
            return True, "Registration successful."
        except Exception as e:
            return False, "An error occurred during registration. Please try again."

    @staticmethod
    def login(username: str, password: str, ip_address: str = None) -> Tuple[bool, Optional[User], str]:
        """Handles user login, lockout checks, and attempts logging."""
        if not username or not password:
            return False, None, "Invalid username or password."
            
        # Check lockout first
        recent_failures = UserRepository.get_recent_failed_attempts(username, Config.LOCKOUT_DURATION_MINUTES)
        if recent_failures >= Config.MAX_LOGIN_ATTEMPTS:
            UserRepository.log_login_attempt(username, False, ip_address)
            return False, None, f"Account locked due to too many failed attempts. Try again in {Config.LOCKOUT_DURATION_MINUTES} minutes."
            
        user = UserRepository.get_by_username(username)
        if not user:
            UserRepository.log_login_attempt(username, False, ip_address)
            return False, None, "Invalid username or password." # Generic message
            
        if user.status.upper() != 'ACTIVE':
            UserRepository.log_login_attempt(username, False, ip_address)
            return False, None, "Account is not active."
            
        if verify_password(user.password_hash, password):
            UserRepository.log_login_attempt(username, True, ip_address)
            AuditRepository.log_action(user.user_id, "LOGIN", "User logged in", ip_address)
            return True, user, "Login successful."
        else:
            UserRepository.log_login_attempt(username, False, ip_address)
            return False, None, "Invalid username or password."

    @staticmethod
    def change_password(user_id: int, current_password: str, new_password: str, confirm_password: str) -> Tuple[bool, str]:
        if not all([current_password, new_password, confirm_password]):
            return False, "All fields are required."
            
        if new_password != confirm_password:
            return False, "New passwords do not match."
            
        is_valid_pw, pw_msg = is_valid_password(new_password)
        if not is_valid_pw:
            return False, pw_msg
            
        user = UserRepository.get_by_id(user_id)
        if not user:
            return False, "User not found."
            
        if not verify_password(user.password_hash, current_password):
            return False, "Incorrect current password."
            
        new_hashed_pw = hash_password(new_password)
        try:
            UserRepository.update_password(user_id, new_hashed_pw)
            AuditRepository.log_action(user_id, "PASSWORD_CHANGE", "User changed their password")
            return True, "Password changed successfully. Please log in again."
        except Exception:
            return False, "An error occurred while changing password."
