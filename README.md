# Campus Food Ordering System - Backend

## Setup

1. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
- Copy `.env.example` to `.env`
- Update database credentials and campus coordinates

4. Run application:
```bash
python run.py
```

API will be available at: http://localhost:8000
API Documentation: http://localhost:8000/docs

## Database Setup

Ensure PostgreSQL is installed and create database:
```sql
CREATE DATABASE campusbite;
```

## Project Structure

```
app/
├── routers/        # API endpoints
├── models.py       # Database models
├── schemas.py      # Pydantic schemas
├── auth.py         # Authentication
├── database.py     # DB connection
├── config.py       # Settings
└── main.py         # FastAPI app
```
