from pydantic import BaseModel
from decimal import Decimal

class ItemCreate(BaseModel):
    name: str
    base_price: Decimal
    current_price: Decimal | None = None
    quantity: int
    quantity_sold: int | None = 0
    tier: int