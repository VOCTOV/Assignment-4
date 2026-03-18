from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Root endpoint
@app.get("/")
def read_root():
    return {"Hello": "World"}

# GET request
@app.get("/items/{item_id}")
def read_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "q": q}


# Part 2 class
class Item(BaseModel):
    name: str
    price: float
    is_offer: Optional[bool] = None


# PUT request
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item, q: Optional[str] = None):
    return {
        "item_id": item_id,
        "item": item,
        "q": q
    }