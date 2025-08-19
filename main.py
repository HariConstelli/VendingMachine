from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import SessionLocal, engine, Base
from typing import List
from exceptions import InSufficientAmountException
import crud

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/products/", response_model=List[schemas.ProductOut])
def read_products(db: Session = Depends(get_db)):
    return crud.get_all_products(db)

@app.post("/products/", response_model=schemas.ProductOut)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@app.post("/vendingmachine")
def vending_machine(request: schemas.ProductRequest, db: Session = Depends(get_db)):
    total_cost = 0
    # Calculate total cost of selected products
    total_cost = 0.0
    for product_id in request.products:
        product = crud.get_product_or_404(db, product_id)
        total_cost += product.price

    if request.amount_given < total_cost:
        raise InSufficientAmountException()
    
    for product_id in request.products:
        crud.update_inventory(db, product_id)

    # Calculate change
    change = request.amount_given - total_cost
    denominations = [100, 50, 20, 10, 5, 1]
    coins_to_return = {}

    for coin in denominations:
        coin_count = int(change // coin)
        if coin_count > 0:
            coins_to_return[coin] = coin_count
            change = round(change % coin, 2)

    bill = crud.save_billing(db, total=total_cost, given=request.amount_given, change=request.amount_given - total_cost)

    return {
        "message": "Thank you for your purchase!",
        "total_cost": total_cost,
        "amount_given": request.amount_given,
        "change_amount": request.amount_given - total_cost,
        "coins_to_return": coins_to_return,
        "billing_id": bill.id
    }

@app.get("/billing/", response_model=List[schemas.BillingOut])
def get_billing_history(db: Session = Depends(get_db)):
    return db.query(models.BillingHistory).all()
