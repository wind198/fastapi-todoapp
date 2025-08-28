from fastapi import APIRouter, Depends, HTTPException, status

from app.auth.requests import UserCreate, UserLogin
from app.auth.responses import UserResponse, TokenResponse
from app.auth.service import AuthService
from app.auth.dependencies import get_current_user_dependency, get_auth_service
from app.auth.models import User

router = APIRouter(prefix="/auth", tags=["authentication"])

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(
    user: UserCreate,
    auth_service: AuthService = Depends(get_auth_service)
):
    """
    Register a new user
    """
    return await auth_service.create_user(user)

@router.post("/login", response_model=TokenResponse)
async def login(
    user_credentials: UserLogin,
    auth_service: AuthService = Depends(get_auth_service)
):
    """
    Login user and return access token
    """
    return await auth_service.login_user(user_credentials)

@router.post("/logout", status_code=status.HTTP_200_OK)
async def logout(
    current_user: User = Depends(get_current_user_dependency)
):
    """
    Logout user (client should discard the token)
    """
    return {"message": "Successfully logged out"}

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user: User = Depends(get_current_user_dependency)
):
    """
    Get current user information
    """
    return current_user

@router.get("/protected")
async def protected_route(
    current_user: User = Depends(get_current_user_dependency)
):
    """
    Example protected route that requires authentication
    """
    return {
        "message": "This is a protected route",
        "user_id": current_user.id,
        "username": current_user.username
    }
