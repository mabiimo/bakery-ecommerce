from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from typing import List
from app.core.database import get_db
from app.core.security import get_current_user, get_current_admin
from app.models.order import CartItem, Order, OrderItem, OrderStatus
from app.models.product import Product
from app.schemas.schemas import CheckoutRequest, OrderOut, OrderStatusUpdate, RevenueStats
from app.core.config import settings
import stripe

stripe.api_key = settings.STRIPE_SECRET_KEY

router = APIRouter(prefix="/api/orders", tags=["orders"])

@router.post("/checkout", response_model=dict)
def checkout(data: CheckoutRequest, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    cart_items = db.query(CartItem).filter(CartItem.user_id == current_user.id).all()
    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    total = 0
    order_items_data = []
    for item in cart_items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        if not product or not product.is_active:
            raise HTTPException(status_code=400, detail=f"Product {item.product_id} unavailable")
        if product.stock < item.quantity:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for {product.name}")
        total += product.price * item.quantity
        order_items_data.append({"product": product, "quantity": item.quantity, "price": product.price})

    # Create order
    order = Order(
        user_id=current_user.id,
        total_amount=total,
        shipping_address=data.shipping_address,
        notes=data.notes,
        status="pending"
    )
    db.add(order)
    db.flush()

    for oi in order_items_data:
        order_item = OrderItem(
            order_id=order.id,
            product_id=oi["product"].id,
            quantity=oi["quantity"],
            unit_price=oi["price"]
        )
        db.add(order_item)
        oi["product"].stock -= oi["quantity"]

    db.query(CartItem).filter(CartItem.user_id == current_user.id).delete()
    db.commit()
    db.refresh(order)

    # Create Stripe Payment Intent
    try:
        intent = stripe.PaymentIntent.create(
            amount=int(total * 100),  # cents
            currency="idr",
            metadata={"order_id": order.id, "user_id": current_user.id},
        )
        order.stripe_payment_intent_id = intent.id
        db.commit()
        return {
            "order_id": order.id,
            "client_secret": intent.client_secret,
            "total_amount": total,
            "stripe_publishable_key": settings.STRIPE_PUBLISHABLE_KEY
        }
    except Exception as e:
        # Fallback: return order without stripe (for testing without real Stripe keys)
        return {
            "order_id": order.id,
            "client_secret": None,
            "total_amount": total,
            "stripe_publishable_key": settings.STRIPE_PUBLISHABLE_KEY,
            "error": str(e)
        }

@router.post("/{order_id}/confirm-payment")
def confirm_payment(order_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id, Order.user_id == current_user.id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    order.status = "paid"
    db.commit()
    return {"message": "Payment confirmed", "order_id": order_id}

@router.get("/my", response_model=List[OrderOut])
def my_orders(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Order).filter(Order.user_id == current_user.id).order_by(Order.created_at.desc()).all()

@router.get("/{order_id}", response_model=OrderOut)
def get_order(order_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if not current_user.is_admin and order.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")
    return order

# --- Admin ---
@router.get("", response_model=List[OrderOut])
def list_all_orders(db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    return db.query(Order).order_by(Order.created_at.desc()).all()

@router.put("/{order_id}/status", response_model=OrderOut)
def update_order_status(order_id: int, data: OrderStatusUpdate, db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    order.status = data.status
    db.commit()
    db.refresh(order)
    return order

@router.get("/admin/revenue", response_model=RevenueStats)
def get_revenue(db: Session = Depends(get_db), admin=Depends(get_current_admin)):
    total_revenue = db.query(func.sum(Order.total_amount)).filter(Order.status == "paid").scalar() or 0
    total_orders = db.query(func.count(Order.id)).scalar() or 0
    paid_orders = db.query(func.count(Order.id)).filter(Order.status == "paid").scalar() or 0
    pending_orders = db.query(func.count(Order.id)).filter(Order.status == "pending").scalar() or 0

    # Top products by sales
    top_products_raw = db.execute(
        __import__("sqlalchemy").text("""
            SELECT p.name, SUM(oi.quantity) as total_qty, SUM(oi.quantity * oi.unit_price) as revenue
            FROM order_items oi
            JOIN products p ON p.id = oi.product_id
            JOIN orders o ON o.id = oi.order_id
            WHERE o.status = 'paid'
            GROUP BY p.id, p.name
            ORDER BY revenue DESC
            LIMIT 5
        """)
    ).fetchall()

    top_products = [{"name": r[0], "quantity": int(r[1]), "revenue": float(r[2])} for r in top_products_raw]

    # Monthly revenue
    monthly_raw = db.execute(
        __import__("sqlalchemy").text("""
            SELECT TO_CHAR(created_at, 'YYYY-MM') as month, SUM(total_amount) as revenue
            FROM orders
            WHERE status = 'paid'
            GROUP BY month
            ORDER BY month DESC
            LIMIT 12
        """)
    ).fetchall()

    monthly_revenue = [{"month": r[0], "revenue": float(r[1])} for r in monthly_raw]

    return RevenueStats(
        total_revenue=total_revenue,
        total_orders=total_orders,
        paid_orders=paid_orders,
        pending_orders=pending_orders,
        top_products=top_products,
        monthly_revenue=monthly_revenue
    )
