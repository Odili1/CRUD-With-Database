from pydantic import BaseModel
from typing import List
from datetime import datetime

class ProductsDto(BaseModel):
    name: str
    description: str
    cost: float
    picture: List[str]

class ProductResponseDto(ProductsDto):
    id: int
    createdAt: datetime
    updatedAt: datetime

class PaginatedResponseDto(BaseModel):
    data: List[ProductResponseDto]
    total_items: int
    page_number: int
    total_pages: int
    page_size: int

