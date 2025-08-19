from sqlalchemy.orm import Session
import models
from exceptions import ProductNotAvailableException

def get_all_products(db: Session):
    return db.query(models.Product).all()

def get_product_or_404(db: Session, product_id: int):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product or product.quantity <= 0:
        raise ProductNotAvailableException(product_id)
    return product

def update_inventory(db: Session, product_id: int):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    product.quantity -= 1
    db.commit()

def save_billing(db: Session, total, given, change):
    bill = models.BillingHistory(
        total_amount=total,
        amount_given=given,
        change_returned=change
    )
    db.add(bill)
    db.commit()
    db.refresh(bill)
    return bill
