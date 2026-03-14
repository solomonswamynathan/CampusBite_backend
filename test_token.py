from jose import jwt
from app.config import settings

# Paste your token here from browser localStorage
token = input("Enter token: ")

try:
    payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    print(f"User ID: {payload.get('sub')}")
    print(f"Role: {payload.get('role')}")
    print(f"Full payload: {payload}")
except Exception as e:
    print(f"Error: {e}")
