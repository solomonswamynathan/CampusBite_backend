from fastapi import APIRouter, Request, Depends, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from app.auth import get_current_user
from app.models import User, UserRole

router = APIRouter(tags=["admin-web"])
templates = Jinja2Templates(directory="templates")

@router.get("/admin/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.get("/admin/logout")
def logout():
    return RedirectResponse(url="/admin/login")

@router.get("/admin/dashboard", response_class=HTMLResponse)
def dashboard_page(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@router.get("/admin/vendors", response_class=HTMLResponse)
def vendors_page(request: Request):
    return templates.TemplateResponse("vendors.html", {"request": request})

@router.get("/admin/students", response_class=HTMLResponse)
def students_page(request: Request):
    return templates.TemplateResponse("students.html", {"request": request})

@router.get("/admin/orders", response_class=HTMLResponse)
def orders_page(request: Request):
    return templates.TemplateResponse("orders.html", {"request": request})
