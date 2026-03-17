"""User registration and authentication service."""

from typing import Optional
from sqlalchemy.orm import Session
from backend.app.models.user import User, Base
from backend.app.auth.password import PasswordManager

class UserService:
    """Service for handling user registration and authentication."""
    
    def __init__(self, db_session: Session):
        self.db = db_session
    
    def register_user(self, email: str, username: str, password: str) -> User:
        """
        Register a new user with secure password.
        
        Args:
            email: User's email address
            username: Username
            password: Plain text password
            
        Returns:
            User: Newly created user
            
        Raises:
            ValueError: If email or username already exists
        """
        # Check for existing email
        existing_user = self.db.query(User).filter(
            (User.email == email) | (User.username == username)
        ).first()
        
        if existing_user:
            if existing_user.email == email:
                raise ValueError("Email already registered")
            else:
                raise ValueError("Username already taken")
        
        # Create new user with hashed password
        new_user = User.create_user(email=email, username=username, password=password)
        
        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)
        
        return new_user
    
    def authenticate_user(self, username_or_email: str, password: str) -> Optional[User]:
        """
        Authenticate a user with username/email and password.
        
        Args:
            username_or_email: Username or email to login with
            password: Plain text password
            
        Returns:
            User: Authenticated user if credentials are valid, None otherwise
        """
        user = self.db.query(User).filter(
            (User.username == username_or_email) | (User.email == username_or_email)
        ).first()
        
        if user and user.check_password(password):
            return user
        
        return None
    
    def change_password(self, user_id: int, old_password: str, new_password: str) -> bool:
        """
        Change user's password.
        
        Args:
            user_id: User's ID
            old_password: Current plain text password
            new_password: New plain text password
            
        Returns:
            bool: True if password changed successfully, False otherwise
        """
        user = self.db.query(User).filter(User.id == user_id).first()
        
        if not user or not user.check_password(old_password):
            return False
        
        user.set_password(new_password)
        self.db.commit()
        
        return True
    
    def reset_password_token(self, email: str) -> str:
        """
        Generate a secure password reset token.
        
        Args:
            email: User's email address
            
        Returns:
            str: Secure token
            
        Raises:
            ValueError: If email not found
        """
        user = self.db.query(User).filter(User.email == email).first()
        
        if not user:
            raise ValueError("Email not found")
        
        # Generate secure token for password reset
        token = PasswordManager.generate_secure_token(32)
        
        # TODO: Store token with expiration (implement in separate module)
        
        return token
