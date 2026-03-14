from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Student, Order, OrderItem, MenuItem, Vendor, UserRole, OrderStatus
from app.schemas import StudentCreate, OrderCreate
from app.auth import hash_password, get_current_user
from app.utils import is_within_campus

router = APIRouter(prefix="/student", tags=["student"])

@router.post("/register")
def register_student(student_data: StudentCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.mobile == student_data.mobile).first():
        raise HTTPException(status_code=400, detail="Mobile already registered")
    
    user = User(mobile=student_data.mobile, password_hash=hash_password(student_data.password), role="student")
    db.add(user)
    db.flush()
    
    student = Student(
        user_id=user.id,
        name=student_data.name,
        college_id=student_data.college_id,
        email=student_data.email
    )
    db.add(student)
    db.commit()
    return {"message": "Student registered, awaiting approval"}

@router.post("/orders")
def place_order(order_data: OrderCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not is_within_campus(order_data.latitude, order_data.longitude):
        raise HTTPException(status_code=403, detail="Ordering allowed only within campus area")
    
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    total = 0
    
    order = Order(student_id=student.id, vendor_id=order_data.vendor_id, total_amount=0)
    db.add(order)
    db.flush()
    
    for item in order_data.items:
        menu_item = db.query(MenuItem).filter(MenuItem.id == item.menu_item_id).first()
        if not menu_item or not menu_item.is_available:
            raise HTTPException(status_code=400, detail=f"Item {item.menu_item_id} not available")
        
        order_item = OrderItem(order_id=order.id, menu_item_id=item.menu_item_id, quantity=item.quantity, price=menu_item.price)
        db.add(order_item)
        total += menu_item.price * item.quantity
    
    order.total_amount = total
    db.commit()
    return {"message": "Order placed", "order_id": order.id}

@router.get("/orders")
def get_student_orders(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    student = db.query(Student).filter(Student.user_id == current_user.id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student profile not found")
    
    orders = db.query(Order).filter(Order.student_id == student.id).all()
    
    result = []
    for order in orders:
        order_dict = {
            "id": order.id,
            "vendor_id": order.vendor_id,
            "status": order.status,
            "total_amount": order.total_amount,
            "created_at": order.created_at,
            "updated_at": order.updated_at,
            "items": [{
                "menu_item_id": item.menu_item_id,
                "name": item.menu_item.name,
                "quantity": item.quantity,
                "price": item.price
            } for item in order.items]
        }
        result.append(order_dict)
    
    return result

@router.get("/vendors")
def get_vendors(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != "student":
        raise HTTPException(status_code=403, detail="Student access required")
    
    vendors = db.query(Vendor).filter(Vendor.is_approved == True).all()
    return vendors

@router.get("/vendors/{vendor_id}/menu")
def get_vendor_menu(vendor_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != "student":
        raise HTTPException(status_code=403, detail="Student access required")
    
    vendor = db.query(Vendor).filter(Vendor.id == vendor_id, Vendor.is_approved == True).first()
    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor not found")
    
    menu_items = db.query(MenuItem).filter(MenuItem.vendor_id == vendor_id, MenuItem.is_available == True).all()
    return menu_items
