# RESTful API Service

A Python-based RESTful API backend service built with FastAPI.

## Features

- User authentication with JWT
- CRUD operations for users and items
- Role-based access control
- SQLAlchemy ORM
- Pydantic data validation
- Environment configuration
- Test coverage

## Tech Stack

- Python 3.10+
- FastAPI
- SQLAlchemy 2.0
- Pydantic 2.0
- Uvicorn
- SQLite (default) / PostgreSQL

## Installation

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Install development dependencies (optional):
   ```bash
   pip install -r requirements-dev.txt
   ```

## Running the Service

### Development Mode

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## API Documentation

Once the service is running, you can access:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Configuration

Create a `.env` file in the root directory with the following variables:

```ini
DATABASE_URL=sqlite:///./sql_app.db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
APP_HOST=0.0.0.0
APP_PORT=8000
APP_DEBUG=false
```

## Testing

Run the tests with:

```bash
pytest
```

## Project Structure

```
service/
├── src/
│   └── app/
│       ├── __init__.py
│       ├── main.py
│       ├── api/
│       │   ├── v1/
│       │   │   ├── auth.py
│       │   │   ├── users.py
│       │   │   └── items.py
│       │   └── dependencies.py
│       ├── core/
│       │   ├── config.py
│       │   └── security.py
│       ├── crud/
│       │   ├── crud_user.py
│       │   └── crud_item.py
│       ├── db/
│       │   ├── models/
│       │   ├── base.py
│       │   └── session.py
│       ├── schemas/
│       │   ├── user.py
│       │   └── item.py
│       └── utils/
│           └── helpers.py
├── tests/
├── .env
├── .gitignore
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
└── README.md
```