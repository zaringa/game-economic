from fastapi import APIRouter
import app.schemas.item as item_schema

router = APIRouter()

@router.get("/")
async def read_root():
    return {"message": "Welcome to the Market Service!"}

@router.post("/items/")
async def create_item(item: item_schema.ItemCreate):
    return {"item": item}

