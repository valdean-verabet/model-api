import boto3
from app.domain.item import Item
from typing import List
import os

DYNAMO_ENDPOINT = os.getenv("DYNAMODB_ENDPOINT", "http://dynamodb:8000")
DYNAMO_TABLE = os.getenv("DYNAMODB_TABLE", "items")

dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url=DYNAMO_ENDPOINT,
    region_name="us-east-1",
    aws_access_key_id="fakeMyKeyId",
    aws_secret_access_key="fakeSecretAccessKey"
)
table = dynamodb.Table(DYNAMO_TABLE)

class ItemRepository:

    @staticmethod
    def create(item: Item) -> Item:
        table.put_item(Item=item.model_dump())
        return item


    @staticmethod
    def list_all() -> List[Item]:
        resp = table.scan()
        return [Item.model_construct(**i) for i in resp.get("Items", [])]


    @staticmethod
    def get(item_id: str) -> Item:
        resp = table.get_item(Key={"id": item_id})
        item = resp.get("Item")
        return Item.model_construct(**item) if item else None


    @staticmethod
    def update(item_id: str, item: Item) -> Item:
        # Garante que o id não será alterado
        item_dict = item.model_dump()
        item_dict["id"] = item_id
        table.put_item(Item=item_dict)
        return Item.model_construct(**item_dict)

    @staticmethod
    def delete(item_id: str):
        table.delete_item(Key={"id": item_id})
