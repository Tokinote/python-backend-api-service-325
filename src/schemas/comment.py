from typing import Optional
from pydantic import BaseModel


class CommentBase(BaseModel):
    content: Optional[str] = None
    item_id: Optional[int] = None


class CommentCreate(CommentBase):
    content: str
    item_id: int


class CommentUpdate(CommentBase):
    pass


class CommentInDBBase(CommentBase):
    id: int
    author_id: int
    item_id: int
    content: str

    class Config:
        from_attributes = True


class Comment(CommentInDBBase):
    pass


class CommentInDB(CommentInDBBase):
    pass
