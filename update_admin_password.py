from app.database import SessionLocal
from app.models import User
from app.auth import hash_password

db = SessionLocal()

admin = db.query(User).filter(User.mobile == "9999999999").first()
if admin:
    admin.password_hash = hash_password("admin123")
    db.commit()
    print("Admin password updated successfully")
else:
    print("Admin user not found")

db.close()
