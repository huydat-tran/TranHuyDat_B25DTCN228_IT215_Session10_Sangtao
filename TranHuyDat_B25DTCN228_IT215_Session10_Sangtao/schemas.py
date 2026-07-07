from pydantic import BaseModel
from typing import Any, Optional
from datetime import datetime


class MembershipCreate(BaseModel):
    card_number: str
    customer_id: int


class StandardResponse(BaseModel):
    success: bool
    status_code: int
    message: str
    data: Optional[Any] = None
    error_details: Optional[str] = None
    timestamp: datetime
