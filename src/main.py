from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

# Initialize the FastAPI application
app = FastAPI(
    title="python-backend api service-325",
    description="A high python backend api service project demonstrating best practices.",
    version="0.1.0"
)

class HealthResponse(BaseModel):
    status: str
    version: str

class ItemResponse(BaseModel):
    item_id: int
    query: Optional[str] = None

@app.get("/", response_model=HealthResponse, tags=["Core Functionality"])
async def root():
    """
    Root endpoint to verify the API is running successfully.
    """
    return HealthResponse(status="ok", version="0.1.0")

@app.get("/api/v1/items/{item_id}", response_model=ItemResponse, tags=["Core Functionality"])
async def read_item(item_id: int, q: Optional[str] = None):
    """
    Retrieve an item by its ID with an optional query parameter.
    """
    return ItemResponse(item_id=item_id, query=q)
