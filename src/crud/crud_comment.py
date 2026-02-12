from typing import List
from sqlalchemy.orm import Session

from src.crud.base import CRUDBase
from src.models.comment import Comment
from src.schemas.comment import CommentCreate, CommentUpdate


class CRUDComment(CRUDBase[Comment, CommentCreate, CommentUpdate]):
    def create_with_author(
        self, db: Session, *, obj_in: CommentCreate, author_id: int, item_id: int
    ) -> Comment:
        obj_in_data = obj_in.model_dump()
        db_obj = self.model(**obj_in_data, author_id=author_id, item_id=item_id)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_multi_by_item(
        self, db: Session, *, item_id: int, skip: int = 0, limit: int = 100
    ) -> List[Comment]:
        # FIX: Previously incorrectly filtered by author_id instead of item_id
        return (
            db.query(self.model)
            .filter(Comment.item_id == item_id)
            .offset(skip)
            .limit(limit)
            .all()
        )


comment = CRUDComment(Comment)
