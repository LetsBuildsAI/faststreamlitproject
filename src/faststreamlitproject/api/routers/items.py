from __future__ import annotations

from typing import Any, Dict

from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/items", tags=["items"])


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, examples=["Widget"])
    price: float = Field(..., gt=0, examples=[9.99])


class ItemResponse(BaseModel):
    item_id: int
    name: str
    price: float


@router.get("/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int) -> ItemResponse:
    """Sample read — returns static data for any id."""
    return ItemResponse(item_id=item_id, name="Sample item", price=1.0)


@router.post("", response_model=Dict[str, Any])
async def create_item(payload: ItemCreate) -> Dict[str, Any]:
    """Sample write — echoes validated body."""
    return {"received": payload.model_dump(), "note": "not persisted"}
