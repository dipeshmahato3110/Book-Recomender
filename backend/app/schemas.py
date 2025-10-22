from pydantic import BaseModel
from typing import Optional

class BookOut(BaseModel):
    id: int
    title: str
    author: Optional[str] = None
    avg_rating: Optional[float] = None

    class Config:
        orm_mode = True
