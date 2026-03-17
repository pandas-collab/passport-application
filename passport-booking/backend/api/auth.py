from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from backend.core.security import verify_password, create_access_token
from backend.db.crud import create_user, get_user_by_email, get_user_by_username
from backend.db.dep import async_session
from backend.schemas.auth import (
    RegisterRequest, 
    RegisterResponse, 
    LoginRequest, 
    LoginResponse, 
    ErrorResponse
)

auth_router = APIRouter(tags=["authentication"])

@auth_router.post(
    "/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {"model": ErrorResponse},
        409: {"model": ErrorResponse}
    }
)
async def register(
    request: RegisterRequest,
    db: AsyncSession = Depends(async_session)
):
    # Check if email already exists
    if await get_user_by_email(db, request.email):
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    
    # Check if username already exists
    if await get_user_by_username(db, request.username):
        raise HTTPException(
            status_code=400,
            detail="Username already taken"
        )
    
    user = await create_user(db, request)
    return RegisterResponse(
        id=user.id,
        username=user.username,
        email=user.email
    )

@auth_router.post(
    "/login",
    response_model=LoginResponse,
    status_code=status.HTTP_200_OK,
    responses={400: {"model": ErrorResponse}}
)
async def login(
    request: LoginRequest,
    db: AsyncSession = Depends(async_session)
):
    # First try email
    user = await get_user_by_email(db, request.identifier)
    
    # Then try username
    if not user:
        user = await get_user_by_username(db, request.identifier)
    
    if not user or not verify_password(request.password, user.password_hash):
        raise HTTPException(
            status_code=400,
            detail="Incorrect credentials"
        )
    
    access_token = create_access_token(user.id)
    
    return LoginResponse(
        access_token=access_token,
        token_type="bearer",
        id=user.id,
        username=user.username
    )
