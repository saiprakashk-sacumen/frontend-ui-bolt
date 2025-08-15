# FastAPI Authentication API

A production-ready FastAPI backend application with PostgreSQL database, JWT authentication, and user management.

## Features

- **User Registration**: Create new users with email validation
- **User Login**: Authenticate users and return JWT tokens
- **Password Security**: Uses bcrypt for password hashing
- **JWT Authentication**: Secure token-based authentication
- **Database Migrations**: Alembic for database schema management
- **Modular Architecture**: Clean separation of concerns

## Project Structure

```
├── main.py                 # FastAPI application entry point
├── database.py             # Database configuration and session management
├── requirements.txt        # Python dependencies
├── .env                   # Environment variables
├── alembic.ini            # Alembic configuration
├── alembic/               # Database migration files
│   ├── env.py
│   └── script.py.mako
├── models/                # SQLAlchemy database models
│   └── user.py
├── schemas/               # Pydantic schemas for request/response
│   └── user.py
├── routes/                # API endpoints
│   └── auth.py
└── auth/                  # Authentication utilities
    └── auth.py
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- PostgreSQL database running in Docker
- Docker (optional, for database)

### 1. Start PostgreSQL Database

```bash
docker run -d \
  --name fastapi-postgres \
  -e POSTGRES_USER=fastapi_user \
  -e POSTGRES_PASSWORD=fastapi_pass \
  -e POSTGRES_DB=fastapi_db \
  -p 5432:5432 \
  postgres:13
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment Configuration

Update the `.env` file with your configuration:

```env
DATABASE_URL=postgresql://fastapi_user:fastapi_pass@fastapi-postgres:5432/fastapi_db
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 4. Initialize Database Migrations

```bash
alembic init alembic
alembic revision --autogenerate -m "Create users table"
alembic upgrade head
```

### 5. Run the Application

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

### User Registration
- **POST** `/auth/register`
- **Body**: `{"name": "John Doe", "email": "john@example.com", "password": "securepassword"}`
- **Response**: User details (without password)

### User Login
- **POST** `/auth/login`
- **Body**: `{"email": "john@example.com", "password": "securepassword"}`
- **Response**: `{"access_token": "...", "token_type": "bearer"}`

### Health Check
- **GET** `/health`
- **Response**: `{"status": "healthy"}`

## Testing the API

You can test the API using curl:

### Register a new user:
```bash
curl -X POST "http://localhost:8000/auth/register" \
     -H "Content-Type: application/json" \
     -d '{"name": "John Doe", "email": "john@example.com", "password": "securepassword"}'
```

### Login:
```bash
curl -X POST "http://localhost:8000/auth/login" \
     -H "Content-Type: application/json" \
     -d '{"email": "john@example.com", "password": "securepassword"}'
```

## Database Migrations

### Create a new migration:
```bash
alembic revision --autogenerate -m "Description of changes"
```

### Apply migrations:
```bash
alembic upgrade head
```

### Rollback migrations:
```bash
alembic downgrade -1
```

## Security Considerations

- Change the `SECRET_KEY` in production
- Use environment variables for sensitive data
- Configure CORS properly for production
- Consider rate limiting for authentication endpoints
- Use HTTPS in production
- Implement password complexity requirements
- Add input validation and sanitization

## Technologies Used

- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM
- **Alembic**: Database migration tool
- **PostgreSQL**: Robust relational database
- **Passlib**: Password hashing library
- **Python-JOSE**: JWT token handling
- **Pydantic**: Data validation using Python type annotations