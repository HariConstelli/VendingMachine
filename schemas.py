from pydantic import BaseModel
from typing import List
from datetime import datetime
class ProductCreate(BaseModel):
    id : int | None
    name: str
    description: str | None = None
    price: int
    quantity: int

class ProductOut(ProductCreate):
    id: int

    class Config:
        from_attributes = True

class ProductRequest(BaseModel):
    products: List[int]  
    amount_given: int  

class BillingOut(BaseModel):
    id: int
    total_amount: float
    amount_given: float
    change_returned: float
    timestamp: datetime

    class Config:
        from_attributes = True

class BillingIn(BaseModel):
    total_amount: float
    amount_given: float
    change_returned: float