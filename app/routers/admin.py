from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import User, Vendor, Student, Order, OrderStatus, UserRole
from app.auth import get_current_user, hash_password

router = APIRouter(prefix="/api/admin", tags=["admin"])

def require_admin(current_user: User = Depends(get_current_user)):
    if current_user.role not in ["super_admin", "operations_admin"]:
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user

@router.get("/dashboard")
def get_dashboard(db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    total_vendors = db.query(Vendor).count()
    total_students = db.query(Student).count()
    active_orders = db.query(Order).filter(Order.status.in_(["placed", "accepted", "preparing"])).count()
    completed_orders = db.query(Order).filter(Order.status == "completed").count()
    cancelled_orders = db.query(Order).filter(Order.status == "cancelled").count()
    
    return {
        "total_vendors": total_vendors,
        "total_students": total_students,
        "active_orders": active_orders,
        "completed_orders": completed_orders,
        "cancelled_orders": cancelled_orders
    }

@router.get("/vendors")
def list_vendors(db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    from sqlalchemy.orm import joinedload
    vendors = db.query(Vendor).options(joinedload(Vendor.user)).all()
    return vendors

@router.put("/vendors/{vendor_id}/approve")
def approve_vendor(vendor_id: int, db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    vendor = db.query(Vendor).filter(Vendor.id == vendor_id).first()
    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor not found")
    vendor.is_approved = True
    vendor.user.is_active = True
    db.commit()
    return {"message": "Vendor approved"}

@router.put("/vendors/{vendor_id}/deactivate")
def deactivate_vendor(vendor_id: int, db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    vendor = db.query(Vendor).filter(Vendor.id == vendor_id).first()
    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor not found")
    vendor.user.is_active = False
    db.commit()
    return {"message": "Vendor deactivated"}

@router.get("/students")
def list_students(db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    from sqlalchemy.orm import joinedload
    students = db.query(Student).options(joinedload(Student.user)).all()
    return students

@router.put("/students/{student_id}/approve")
def approve_student(student_id: int, db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    student.is_approved = True
    student.user.is_active = True
    db.commit()
    return {"message": "Student approved"}

@router.get("/orders")
def list_orders(db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    orders = db.query(Order).all()
    return orders
