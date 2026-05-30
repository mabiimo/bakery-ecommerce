from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.order import CartItem
from app.models.product import Product
from app.schemas.schemas import CartItemCreate, CartItemUpdate, CartItemOut

router = APIRouter(prefix="/api/cart", tags=["cart"])

@router.get("", response_model=List[CartItemOut])
def get_cart(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(CartItem).filter(CartItem.user_id == current_user.id).all()

@router.post("", response_model=CartItemOut)
def add_to_cart(data: CartItemCreate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == data.product_id, Product.is_active == True).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.stock < data.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    existing = db.query(CartItem).filter(
        CartItem.user_id == current_user.id,
        CartItem.product_id == data.product_id
    ).first()

    if existing:
        existing.quantity += data.quantity
        if product.stock < existing.quantity:
            raise HTTPException(status_code=400, detail="Insufficient stock")
        db.commit()
        db.refresh(existing)
        return existing

    item = CartItem(user_id=current_user.id, product_id=data.product_id, quantity=data.quantity)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.put("/{item_id}", response_model=CartItemOut)
def update_cart_item(item_id: int, data: CartItemUpdate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.user_id == current_user.id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    if data.quantity <= 0:
        db.delete(item)
        db.commit()
        return item
    product = db.query(Product).filter(Product.id == item.product_id).first()
    if product.stock < data.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    item.quantity = data.quantity
    db.commit()
    db.refresh(item)
    return item

@router.delete("/{item_id}")
def remove_from_cart(item_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.user_id == current_user.id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    db.delete(item)
    db.commit()
    return {"message": "Item removed"}

@router.delete("")
def clear_cart(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    db.query(CartItem).filter(CartItem.user_id == current_user.id).delete()
    db.commit()
    return {"message": "Cart cleared"}
