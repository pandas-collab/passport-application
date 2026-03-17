from pydantic import BaseModel, Field, EmailStr, validator

class RegisterRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=32)
    email: EmailStr
    password: str = Field(..., min_length=6)

    @validator('username')
    def username_alphanumeric(cls, v):
        if not v.isalnum():
            raise ValueError('Username must be alphanumeric')
        return v

class RegisterResponse(BaseModel):
    id: int
    username: str
    email: str

class LoginRequest(BaseModel):
    identifier: str  # email or username
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    id: int
    username: str

class ErrorResponse(BaseModel):
    detail: str
