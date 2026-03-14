-- Run this after installing PostgreSQL
-- Command: psql -U postgres -f setup_db.sql

-- Drop database if exists and recreate
DROP DATABASE IF EXISTS campusbite;
CREATE DATABASE campusbite;

\c campusbite

-- Create tables
CREATE TYPE user_role AS ENUM ('super_admin', 'operations_admin', 'vendor', 'student');
CREATE TYPE order_status AS ENUM ('placed', 'accepted', 'preparing', 'ready', 'completed', 'cancelled');

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    mobile VARCHAR(15) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role user_role NOT NULL,
    is_active BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE vendors (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    vendor_name VARCHAR(100) NOT NULL,
    brand_name VARCHAR(100) NOT NULL,
    latitude FLOAT NOT NULL,
    longitude FLOAT NOT NULL,
    fssai_license VARCHAR(50),
    is_approved BOOLEAN DEFAULT FALSE,
    opening_time VARCHAR(10),
    closing_time VARCHAR(10)
);

CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    name VARCHAR(100) NOT NULL,
    college_id VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100),
    is_approved BOOLEAN DEFAULT FALSE
);

CREATE TABLE menu_items (
    id SERIAL PRIMARY KEY,
    vendor_id INTEGER REFERENCES vendors(id),
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price FLOAT NOT NULL,
    quantity INTEGER DEFAULT 0,
    image_url VARCHAR(255),
    category VARCHAR(50) NOT NULL,
    prep_time INTEGER NOT NULL,
    is_available BOOLEAN DEFAULT TRUE
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES students(id),
    vendor_id INTEGER REFERENCES vendors(id),
    status order_status DEFAULT 'placed',
    total_amount FLOAT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE order_items (
    id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(id),
    menu_item_id INTEGER REFERENCES menu_items(id),
    quantity INTEGER NOT NULL,
    price FLOAT NOT NULL
);

CREATE TABLE notifications (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    title VARCHAR(100) NOT NULL,
    message TEXT NOT NULL,
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert sample data

-- Admin user (password: admin123)
INSERT INTO users (mobile, password_hash, role, is_active) VALUES 
('9999999999', '$2b$12$Tn7MilFSsnHjXNKooO5qf.5c.3BbbsnjK3OfsJDVaC7PV8T5JcVF6', 'super_admin'::user_role, TRUE);

-- Vendor users (password: vendor123)
INSERT INTO users (mobile, password_hash, role, is_active) VALUES 
('9876543210', '$2b$12$8Z8qXqZ9YqZ9YqZ9YqZ9YuZ9YqZ9YqZ9YqZ9YqZ9YqZ9YqZ9YqZ9Y', 'vendor'::user_role, TRUE),
('9876543211', '$2b$12$8Z8qXqZ9YqZ9YqZ9YqZ9YuZ9YqZ9YqZ9YqZ9YqZ9YqZ9YqZ9YqZ9Y', 'vendor'::user_role, TRUE);

-- Student users (password: student123)
INSERT INTO users (mobile, password_hash, role, is_active) VALUES 
('9123456780', '$2b$12$7Y7pWpY8XpY8XpY8XpY8XtY8XpY8XpY8XpY8XpY8XpY8XpY8XpY8X', 'student'::user_role, TRUE),
('9123456781', '$2b$12$7Y7pWpY8XpY8XpY8XpY8XtY8XpY8XpY8XpY8XpY8XpY8XpY8XpY8X', 'student'::user_role, TRUE);

-- Vendors
INSERT INTO vendors (user_id, vendor_name, brand_name, latitude, longitude, fssai_license, is_approved) VALUES 
(2, 'Raj Foods', 'Raj Canteen', 12.9716, 77.5946, 'FSSAI12345', TRUE),
(3, 'Tasty Bites', 'Campus Cafe', 12.9720, 77.5950, 'FSSAI67890', TRUE);

-- Students
INSERT INTO students (user_id, name, college_id, email, is_approved) VALUES 
(4, 'Amit Kumar', 'STU2024001', 'amit@example.com', TRUE),
(5, 'Priya Sharma', 'STU2024002', 'priya@example.com', TRUE);

-- Menu items for Vendor 1
INSERT INTO menu_items (vendor_id, name, description, price, quantity, category, prep_time, is_available) VALUES 
(1, 'Veg Biryani', 'Aromatic rice with vegetables', 120.00, 20, 'Meals', 15, TRUE),
(1, 'Samosa', 'Crispy fried pastry', 20.00, 50, 'Snacks', 5, TRUE),
(1, 'Masala Dosa', 'South Indian crepe with potato filling', 80.00, 15, 'Meals', 10, TRUE),
(1, 'Tea', 'Hot masala tea', 15.00, 100, 'Beverages', 3, TRUE);

-- Menu items for Vendor 2
INSERT INTO menu_items (vendor_id, name, description, price, quantity, category, prep_time, is_available) VALUES 
(2, 'Chicken Burger', 'Grilled chicken burger with fries', 150.00, 10, 'Meals', 12, TRUE),
(2, 'Veg Sandwich', 'Fresh vegetable sandwich', 60.00, 25, 'Snacks', 8, TRUE),
(2, 'Cold Coffee', 'Chilled coffee with ice cream', 80.00, 30, 'Beverages', 5, TRUE);

-- Sample orders
INSERT INTO orders (student_id, vendor_id, status, total_amount) VALUES 
(1, 1, 'completed'::order_status, 140.00),
(2, 2, 'preparing'::order_status, 210.00),
(1, 1, 'placed'::order_status, 100.00);

-- Order items
INSERT INTO order_items (order_id, menu_item_id, quantity, price) VALUES 
(1, 1, 1, 120.00),
(1, 2, 1, 20.00),
(2, 5, 1, 150.00),
(2, 6, 1, 60.00),
(3, 3, 1, 80.00),
(3, 2, 1, 20.00);

-- Sample notifications
INSERT INTO notifications (user_id, title, message) VALUES 
(4, 'Order Accepted', 'Your order #1 has been accepted by Raj Canteen'),
(2, 'New Order', 'You have received a new order #2');
