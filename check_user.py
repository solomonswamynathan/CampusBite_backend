from app.database import SessionLocal
from app.models import User

db = SessionLocal()
user = db.query(User).filter(User.mobile == "9999999999").first()
if user:
    print(f"User found: {user.mobile}")
    print(f"Role: {user.role}")
    print(f"Role type: {type(user.role)}")
    print(f"Is active: {user.is_active}")
else:
    print("User not found")
db.close()
