from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Vendor, MenuItem, Order, UserRole, OrderStatus
from app.schemas import VendorCreate, MenuItemCreate
from datetime import datetime
from app.auth import hash_password, get_current_user

router = APIRouter(prefix="/vendor", tags=["vendor"])

@router.post("/register")
def register_vendor(vendor_data: VendorCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.mobile == vendor_data.mobile).first():
        raise HTTPException(status_code=400, detail="Mobile already registered")
    
    user = User(mobile=vendor_data.mobile, password_hash=hash_password(vendor_data.password), role="vendor")
    db.add(user)
    db.flush()
    
    vendor = Vendor(
        user_id=user.id,
        vendor_name=vendor_data.vendor_name,
        brand_name=vendor_data.brand_name,
        latitude=vendor_data.latitude,
        longitude=vendor_data.longitude,
        fssai_license=vendor_data.fssai_license
    )
    db.add(vendor)
    db.commit()
    return {"message": "Vendor registered, awaiting approval"}

@router.post("/menu")
def add_menu_item(item: MenuItemCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != "vendor":
        raise HTTPException(status_code=403, detail="Vendor access required")
    
    vendor = db.query(Vendor).filter(Vendor.user_id == current_user.id).first()
    menu_item = MenuItem(vendor_id=vendor.id, **item.dict())
    db.add(menu_item)
    db.commit()
    return {"message": "Menu item added"}

@router.get("/orders")
def get_vendor_orders(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    vendor = db.query(Vendor).filter(Vendor.user_id == current_user.id).first()
    orders = db.query(Order).filter(Order.vendor_id == vendor.id).all()
    
    result = []
    for order in orders:
        order_dict = {
            "id": order.id,
            "student_name": order.student.name,
            "status": order.status,
            "total_amount": order.total_amount,
            "created_at": order.created_at,
            "updated_at": order.updated_at,
            "items": [{
                "name": item.menu_item.name,
                "quantity": item.quantity,
                "price": item.price
            } for item in order.items]
        }
        result.append(order_dict)
    
    return result

@router.get("/menu")
def get_menu_items(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != "vendor":
        raise HTTPException(status_code=403, detail="Vendor access required")
    
    vendor = db.query(Vendor).filter(Vendor.user_id == current_user.id).first()
    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor not found")
    
    menu_items = db.query(MenuItem).filter(MenuItem.vendor_id == vendor.id).all()
    return menu_items

@router.patch("/orders/{order_id}/status")
def update_order_status(order_id: int, status: OrderStatus, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != "vendor":
        raise HTTPException(status_code=403, detail="Vendor access required")
    
    vendor = db.query(Vendor).filter(Vendor.user_id == current_user.id).first()
    order = db.query(Order).filter(Order.id == order_id, Order.vendor_id == vendor.id).first()
    
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    order.status = status.value
    order.updated_at = datetime.utcnow()
    db.commit()
    return {"message": "Order status updated", "order_id": order_id, "status": status.value}
