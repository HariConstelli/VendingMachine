from logging import exception
from fastapi import HTTPException

class ProductNotAvailableException(HTTPException):
    def __init__(self, product_id: int):
        super().__init__(status_code=404, detail=f"Product ID {product_id} not available or out of stock")

class InSufficientAmountException(HTTPException):
    def __init__(self):
        super().__init__(status_code=400, detail="Insufficient amount provided for purchase")

class InSufficientAmount(HTTPException):
    def __init__(self,exception: Exception):
        super().__init__(status_code= 400, detail= f"{str(exception)}")
