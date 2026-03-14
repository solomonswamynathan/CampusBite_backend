from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from app.models import UserRole, OrderStatus

class Token(BaseModel):
    access_token: str
    token_type: str

class UserBase(BaseModel):
    mobile: str

class UserCreate(UserBase):
    password: str
    role: UserRole

class VendorCreate(BaseModel):
    vendor_name: str
    brand_name: str
    mobile: str
    password: str
    latitude: float
    longitude: float
    fssai_license: Optional[str] = None

class StudentCreate(BaseModel):
    name: str
    mobile: str
    college_id: str
    password: str
    email: Optional[str] = None

class MenuItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    quantity: int
    category: str
    prep_time: int
    image_url: Optional[str] = None

class OrderItemCreate(BaseModel):
    menu_item_id: int
    quantity: int

class OrderCreate(BaseModel):
    vendor_id: int
    items: List[OrderItemCreate]
    latitude: float
    longitude: float
