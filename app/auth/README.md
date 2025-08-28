# Auth Module Schema Organization

This module follows a clear separation of concerns for Pydantic schemas:

## Schema Files

### `requests.py` - Input Validation Schemas

Schemas used to validate incoming request data from clients:

- `UserCreate`: For user registration requests
- `UserUpdate`: For user profile update requests
- `UserLogin`: For login requests

### `responses.py` - API Response Schemas

Schemas used to define the structure of API responses:

- `UserResponse`: For user data in API responses
- `TokenResponse`: For authentication token responses

### `schemas.py` - JWT Token Schema & Re-exports

This file contains the JWT token payload schema and re-exports other schemas:

- `TokenData`: Typed JWT payload schema with validation
- `UserCreate`, `UserUpdate`, `UserLogin` (from requests.py)
- `UserResponse` (as `User`), `TokenResponse` (as `Token`) (from responses.py)

## JWT Token Typing

The `TokenData` schema provides type safety and validation for JWT payloads:

```python
class TokenData(BaseModel):
    sub: str  # Subject (username)
    exp: datetime  # Expiration time
    iat: Optional[datetime] = None  # Issued at
    user_id: Optional[int] = None  # User ID for future use
    permissions: Optional[list[str]] = None  # User permissions for future use
```

### Benefits of JWT Typing:

1. **Type Safety**: Compile-time validation of JWT payload structure
2. **Auto-completion**: IDE support for payload fields
3. **Validation**: Pydantic validates payload data types
4. **Extensibility**: Easy to add new fields (permissions, roles, etc.)
5. **Documentation**: Clear structure of what's in the token

### Usage in Security Module:

```python
def create_access_token(data: TokenData, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.model_dump()
    # Add expiration time
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: str) -> Optional[TokenData]:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        # Validate and parse the payload using TokenData schema
        token_data = TokenData(**payload)
        return token_data
    except (JWTError, ValueError):
        return None

def get_current_user(token: str) -> str:
    token_data = verify_token(token)
    if token_data is None:
        raise credentials_exception
    return token_data.sub  # Type-safe access to username
```

### Usage in Service Layer:

```python
def login_user(self, user_login: UserLogin) -> dict:
    # ... authentication logic ...

    token_data = TokenData(
        sub=user.username,
        user_id=user.id,
        iat=datetime.now(timezone.utc)
    )
    access_token = create_access_token(data=token_data)

    return {"access_token": access_token, "token_type": "bearer"}
```

## Usage Examples

### In Request Handlers

```python
from app.auth.requests import UserCreate, UserLogin
from app.auth.responses import UserResponse, TokenResponse

@router.post("/register", response_model=UserResponse)
def register(user: UserCreate):
    # user is validated against UserCreate schema
    pass

@router.post("/login", response_model=TokenResponse)
def login(credentials: UserLogin):
    # credentials is validated against UserLogin schema
    pass
```

### In Services

```python
from app.auth.requests import UserCreate, UserLogin

def create_user(self, user: UserCreate) -> User:
    # user is validated against UserCreate schema
    pass
```

## Benefits

1. **Clear Separation**: Input validation vs response formatting
2. **Better Documentation**: API docs clearly show what's expected vs returned
3. **Type Safety**: Clear distinction between input and output types
4. **Maintainability**: Easier to modify request/response structures independently
5. **Backward Compatibility**: Old imports still work through re-exports in `schemas.py`
6. **JWT Type Safety**: Proper typing for JWT payloads with validation
