from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# JWT Token Payload Schema
class TokenData(BaseModel):
    sub: str  # Subject (username)
    exp: Optional[datetime] = None  # Expiration time (set by JWT creation)
    iat: Optional[datetime] = None  # Issued at
    user_id: Optional[int] = None  # User ID for future use

# Re-export request and response schemas for backward compatibility
from .requests import UserCreate, UserUpdate, UserLogin
from .responses import UserResponse as User, TokenResponse as Token
