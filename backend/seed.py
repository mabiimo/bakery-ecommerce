"""
Run this script once to seed the database with admin user and sample products.
Usage: python seed.py
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal, engine, Base
from app.models.user import User
from app.models.product import Product
from app.core.security import get_password_hash
import app.models  # load all models

Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Create admin
admin = db.query(User).filter(User.email == "admin@bakery.com").first()
if not admin:
    admin = User(
        email="admin@bakery.com",
        full_name="Admin Bakery",
        hashed_password=get_password_hash("admin123"),
        is_admin=True,
        auth_provider="local"
    )
    db.add(admin)
    print("✅ Admin created: admin@bakery.com / admin123")

# Sample products
products = [
    {"name": "Black Forest Cake", "description": "Kue coklat klasik dengan ceri dan krim segar", "price": 185000, "stock": 20, "category": "Cake", "image_url": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=400"},
    {"name": "Strawberry Cheesecake", "description": "Cheesecake lembut dengan topping stroberi segar", "price": 165000, "stock": 15, "category": "Cake", "image_url": "https://images.unsplash.com/photo-1533134242443-d4fd215305ad?w=400"},
    {"name": "Croissant Butter", "description": "Croissant renyah dengan mentega premium Perancis", "price": 28000, "stock": 50, "category": "Pastry", "image_url": "https://images.unsplash.com/photo-1555507036-ab1f4038808a?w=400"},
    {"name": "Cinnamon Roll", "description": "Roti gulung kayu manis dengan glasir krim keju", "price": 32000, "stock": 40, "category": "Pastry", "image_url": "https://images.unsplash.com/photo-1608198093002-ad4e005484ec?w=400"},
    {"name": "Macarons Box (12 pcs)", "description": "Macaron premium aneka rasa dalam kotak cantik", "price": 145000, "stock": 25, "category": "Cookies", "image_url": "https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=400"},
    {"name": "Tiramisu", "description": "Tiramisu Italia dengan kopi espresso dan mascarpone", "price": 155000, "stock": 10, "category": "Cake", "image_url": "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=400"},
    {"name": "Almond Cookies (200g)", "description": "Kue kering almond renyah buatan tangan", "price": 65000, "stock": 60, "category": "Cookies", "image_url": "https://images.unsplash.com/photo-1618160702438-9b02ab6515c9?w=400"},
    {"name": "Red Velvet Cake", "description": "Kue merah beludru dengan frosting cream cheese", "price": 195000, "stock": 12, "category": "Cake", "image_url": "https://images.unsplash.com/photo-1586788680434-30d324b2d46f?w=400"},
]

for p_data in products:
    if not db.query(Product).filter(Product.name == p_data["name"]).first():
        db.add(Product(**p_data))
        print(f"✅ Product added: {p_data['name']}")

db.commit()
db.close()
print("\n🎂 Database seeded successfully!")
print("Login as admin: admin@bakery.com / admin123")
