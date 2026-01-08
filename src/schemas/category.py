from typing import Optional

from pydantic import BaseModel


class CategoryBase(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = True


class CategoryCreate(CategoryBase):
    name: str


class CategoryUpdate(CategoryBase):
    pass


class CategoryInDBBase(CategoryBase):
    id: int
    name: str

    class Config:
        orm_mode = True


class Category(CategoryInDBBase):
    pass


class CategoryInDB(CategoryInDBBase):
    pass
