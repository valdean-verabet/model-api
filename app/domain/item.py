
from pydantic import BaseModel, Field
from typing import Optional

class Item(BaseModel):
    id: str = Field(..., title="The ID of the item", max_length=100)
    name: str = Field(..., title="The name of the item", max_length=100)
    description: str = Field(..., title="The description of the item", max_length=1000)

class ItemUpdate(BaseModel):
    name: Optional[str] = Field(None, title="The name of the item", max_length=100)
    description: Optional[str] = Field(None, title="The description of the item", max_length=1000)
