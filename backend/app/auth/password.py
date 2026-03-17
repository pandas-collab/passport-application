"""Secure password hashing and verification utilities."""

import bcrypt
import secrets
from typing import Tuple

class PasswordManager:
    """Handles secure password hashing and verification."""
    
    @staticmethod
    def hash_password(password: str) -> Tuple[str, str]:
        """
        Hash a password with a unique salt.
        
        Args:
            password: Plain text password to hash
            
        Returns:
            Tuple of (hashed_password, salt) as strings
        """
        if not password or len(password) < 8:
            raise ValueError("Password must be at least 8 characters")
            
        # Generate a unique salt
        salt = bcrypt.gensalt()
        
        # Hash the password with the salt and encode to string
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        
        return hashed.decode('utf-8'), salt.decode('utf-8')
    
    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        """
        Verify a plain text password against a hashed password.
        
        Args:
            password: Plain text password to verify
            hashed_password: Previously hashed password
            
        Returns:
            bool: True if password matches, False otherwise
        """
        if not password or not hashed_password:
            return False
            
        try:
            return bcrypt.checkpw(
                password.encode('utf-8'),
                hashed_password.encode('utf-8')
            )
        except Exception:
            return False
    
    @staticmethod
    def generate_secure_token(length: int = 32) -> str:
        """Generate a cryptographically secure random token."""
        return secrets.token_urlsafe(length)
