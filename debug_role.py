from app.database import SessionLocal
from app.models import User

db = SessionLocal()
user = db.query(User).filter(User.mobile == "9999999999").first()

print(f"Role value: '{user.role}'")
print(f"Role type: {type(user.role)}")
print(f"Comparison result: {user.role in ['super_admin', 'operations_admin']}")
print(f"Direct comparison: {user.role == 'super_admin'}")
print(f"Role repr: {repr(user.role)}")

db.close()
