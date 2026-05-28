from pydantic import BaseModel
from typing import Optional


class CartItem(BaseModel):
    item: str
    price: float
    quantity: int


class Event(BaseModel):
    event_id: str
    event_type: str
    user_id: str
    session_id: str
    timestamp: str

    page_name: Optional[str] = None
    search_term: Optional[str] = None

    item: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None

    cart: Optional[list[CartItem]] = None
    total_price: Optional[float] = None


class EventRequest(BaseModel):
    event: Event