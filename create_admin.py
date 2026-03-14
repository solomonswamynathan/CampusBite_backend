from app.database import SessionLocal
from app.models import User, UserRole
from app.auth import hash_password

db = SessionLocal()

# Create super admin
admin = User(
    mobile="9999999999",
    password_hash=hash_password("admin123"),
    role=UserRole.SUPER_ADMIN,
    is_active=True
)

db.add(admin)
db.commit()
print("Admin user created - Mobile: 9999999999, Password: admin123")
db.close()
