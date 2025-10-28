from typing import Optional, List, Dict, Any
from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str = "ok"
    message: str = "healthy"


class ErrorResponse(BaseModel):
    detail: str
    code: Optional[str] = None


class EchoRequest(BaseModel):
    message: str


class EchoResponse(BaseModel):
    echo: str


class Item(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    tags: List[str] = []


class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    tags: List[str] = []


class ItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    tags: Optional[List[str]] = None


class PaginatedItems(BaseModel):
    items: List[Dict[str, Any]]
    total_count: int
    page: int
    per_page: int
