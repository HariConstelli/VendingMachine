from sqlalchemy import Column, Integer, String, Float, DateTime
from database import Base
from datetime import datetime

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), index=True, nullable=False)
    description = Column(String(50))
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)

class BillingHistory(Base):
    __tablename__ = "billing_history"

    id = Column(Integer, primary_key=True)
    total_amount = Column(Float)
    amount_given = Column(Float)
    change_returned = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)
