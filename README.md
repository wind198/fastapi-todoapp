# FastAPI Authentication System

A complete authentication system built with FastAPI, featuring JWT tokens, password hashing, and user management.

## Features

- 🔐 JWT-based authentication
- 🔒 Password hashing with bcrypt
- 👤 User registration and login
- 🛡️ Protected routes with middleware
- 📝 User profile management
- 🚪 Logout functionality
- 🗄️ SQLite database (easily configurable for PostgreSQL)
- 🏗️ Domain-driven architecture

## Installation

1. **Install dependencies:**

   ```bash
   poetry install
   ```

2. **Run the application:**

   ```bash
   poetry run uvicorn app.main:app --reload
   ```

3. **Access the API documentation:**
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## API Endpoints

### Authentication Routes (`/auth`)

| Method | Endpoint          | Description                | Auth Required |
| ------ | ----------------- | -------------------------- | ------------- |
| POST   | `/auth/register`  | Register a new user        | No            |
| POST   | `/auth/login`     | Login and get access token | No            |
| POST   | `/auth/logout`    | Logout (discard token)     | Yes           |
| GET    | `/auth/me`        | Get current user info      | Yes           |
| GET    | `/auth/protected` | Example protected route    | Yes           |

### Public Routes

| Method | Endpoint  | Description     |
| ------ | --------- | --------------- |
| GET    | `/`       | Welcome message |
| GET    | `/health` | Health check    |

## Usage Examples

### 1. Register a User

```bash
curl -X POST "http://localhost:8000/auth/register" \
     -H "Content-Type: application/json" \
     -d '{
       "email": "user@example.com",
       "username": "testuser",
       "password": "securepassword123"
     }'
```

### 2. Login

```bash
curl -X POST "http://localhost:8000/auth/login" \
     -H "Content-Type: application/json" \
     -d '{
       "username": "testuser",
       "password": "securepassword123"
     }'
```

Response:

```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "username": "testuser",
    "email": "user@example.com"
  }
}
```

### 3. Access Protected Route

```bash
curl -X GET "http://localhost:8000/auth/protected" \
     -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 4. Get User Info

```bash
curl -X GET "http://localhost:8000/auth/me" \
     -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 5. Logout

```bash
curl -X POST "http://localhost:8000/auth/logout" \
     -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Testing

Run the test script to verify the authentication system:

```bash
poetry run python test_auth.py
```

## Project Structure

```
fastapi/
├── app/
│   ├── __init__.py
│   ├── main.py                    # Main FastAPI application
│   ├── auth/                      # Auth domain module
│   │   ├── __init__.py
│   │   ├── models.py              # User database model
│   │   ├── schemas.py             # Pydantic schemas
│   │   ├── service.py             # Business logic
│   │   ├── handlers.py            # API routes
│   │   └── deps.py                # Dependencies
│   └── core/                      # Core infrastructure
│       ├── database.py            # Database configuration
│       └── security.py            # JWT and password utilities
├── test_auth.py                   # Test script
└── README.md                      # This file
```

## Architecture

This project follows **Domain-Driven Design (DDD)** principles:

- **Domain Modules**: Each business domain (like `auth`) contains its own models, schemas, services, and handlers
- **Separation of Concerns**: Business logic is separated from API handlers
- **Scalability**: Easy to add new domains without cluttering the codebase
- **Maintainability**: Related code is co-located within domain modules

### Adding New Domains

To add a new domain (e.g., `todos`):

1. Create `app/todos/` directory
2. Add `models.py`, `schemas.py`, `service.py`, `handlers.py`, `deps.py`
3. Import and include the router in `app/main.py`

## Configuration

### Security Settings

Edit `app/core/security.py` to configure:

- `SECRET_KEY`: JWT signing key (change in production!)
- `ALGORITHM`: JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time

### Database Configuration

Edit `app/core/database.py` to change the database:

- **SQLite** (default): `sqlite:///./sql_app.db`
- **PostgreSQL**: `postgresql://user:password@localhost/dbname`

## Security Features

- **Password Hashing**: Uses bcrypt for secure password storage
- **JWT Tokens**: Stateless authentication with configurable expiration
- **Input Validation**: Pydantic schemas for request validation
- **Error Handling**: Proper HTTP status codes and error messages
- **CORS**: Configurable CORS middleware

## Production Deployment

### Using uvicorn directly:

```bash
# Development
poetry run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

# Production
poetry run uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4 --log-level info
```

### Environment Variables

Set these environment variables in production:

```bash
export SECRET_KEY="your-production-secret-key"
export DATABASE_URL="postgresql://user:password@localhost/dbname"
export CORS_ORIGINS="https://yourdomain.com"
```

## Production Considerations

1. **Change the SECRET_KEY** in `app/core/security.py`
2. **Use environment variables** for sensitive configuration
3. **Configure CORS** properly for your frontend domain
4. **Use a production database** (PostgreSQL recommended)
5. **Add rate limiting** for login attempts
6. **Implement refresh tokens** for better security
7. **Add logging** for security events

## Dependencies

- **FastAPI**: Web framework
- **SQLAlchemy**: ORM
- **python-jose**: JWT handling
- **passlib**: Password hashing
- **bcrypt**: Password hashing backend
- **uvicorn**: ASGI server
- **pydantic**: Data validation

## License

This project is open source and available under the MIT License.
