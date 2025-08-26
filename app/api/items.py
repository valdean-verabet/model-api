from fastapi import APIRouter, HTTPException
from app.usecases.item_service import ItemService
from app.domain.item import Item, ItemUpdate
from typing import List

router = APIRouter(prefix="/items", tags=["Items"])

@router.post("/", response_model=Item)
def create_item(item: Item):
    return ItemService.create(item)

@router.get("/", response_model=List[Item])
def list_items():
    return ItemService.list_all()

@router.get("/{item_id}", response_model=Item)
def get_item(item_id: int):
    item = ItemService.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.patch("/{item_id}", response_model=Item)
def update_item(item_id: int, item_update: ItemUpdate):
    return ItemService.partial_update(item_id, item_update)

@router.delete("/{item_id}")
def delete_item(item_id: int):
    ItemService.delete(item_id)
    return {"ok": True}

@router.put("/{item_id}", response_model=Item)
def update_item(item_id: int, item: Item):
    return ItemService.update(item_id, item)
