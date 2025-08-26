
from app.domain.item import Item, ItemUpdate
from app.infra.dynamo_repository import ItemRepository
from typing import List
from fastapi import HTTPException

class ItemService:
    @staticmethod
    def create(item: Item) -> Item:
        return ItemRepository.create(item)

    @staticmethod
    def list_all() -> List[Item]:
        return ItemRepository.list_all()

    @staticmethod
    def get(item_id: str) -> Item:
        item = ItemRepository.get(item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        return item

    @staticmethod
    def partial_update(item_id: str, item_update: ItemUpdate) -> Item:
        item = ItemRepository.get(item_id)
        print(item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        update_data = item_update.model_dump(exclude_unset=True)
        update_data.pop("id", None)
        update_item = item.model_copy(update=update_data)
        return ItemRepository.update(item_id, update_item)

    @staticmethod
    def delete(item_id: str):
        return ItemRepository.delete(item_id)
