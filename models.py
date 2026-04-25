from pydantic import BaseModel
from typing import Optional


class Sale(BaseModel):
    product_name: str
    amount: float
    quantity: int
    category: Optional[str] = None
    sale_date: Optional[str] = None