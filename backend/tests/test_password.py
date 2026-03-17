"""Test password hashing and security features."""

import pytest
from backend.app.auth.password import PasswordManager
from backend.app.models.user import User
from backend.app.services.user_service import UserService

def test_password_hashing():
    """Test password hashing and verification."""
    password = "secure_password123!"
    
    hashed, salt = PasswordManager.hash_password(password)
    
    assert hashed != password
    assert salt is not None
    assert len(hashed) > len(password)
    
    # Test verification
    assert PasswordManager.verify_password(password, hashed) is True
    assert PasswordManager.verify_password("wrong_password", hashed) is False

def test_password_strength():
    """Test password strength requirements."""
    with pytest.raises(ValueError):
        PasswordManager.hash_password("short")  # Too short
    
    assert PasswordManager.hash_password("good_password123!")

def test_user_password_setting():
    """Test user password setting and checking."""
    user = User(email="test@example.com", username="testuser")
    password = "test_password456!"
    
    user.set_password(password)
    
    assert user.password_hash is not None
    assert user.password_salt is not None
    assert user.check_password(password) is True
    assert user.check_password("wrong_password") is False
