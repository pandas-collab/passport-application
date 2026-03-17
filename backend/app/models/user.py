"""User model with secure password storage."""

from datetime import datetime
from typing import Optional
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from backend.app.auth.password import PasswordManager

Base = declarative_base()

class User(Base):
    """User model with secure password storage."""
    
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    password_salt = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def set_password(self, password: str) -> None:
        """Set the user's password securely."""
        hashed_password, salt = PasswordManager.hash_password(password)
        self.password_hash = hashed_password
        self.password_salt = salt
    
    def check_password(self, password: str) -> bool:
        """Check if the provided password is correct."""
        return PasswordManager.verify_password(password, self.password_hash)
    
    @classmethod
    def create_user(cls, email: str, username: str, password: str) -> 'User':
        """Create a new user with secure password."""
        user = cls(email=email, username=username)
        user.set_password(password)
        return user
    
    def __repr__(self) -> str:
        return f"<User(id={self.id}, email='{self.email}', username='{self.username}')>"
