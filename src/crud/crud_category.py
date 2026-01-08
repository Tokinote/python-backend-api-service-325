from typing import List

from sqlalchemy.orm import Session

from src.crud.base import CRUDBase
from src.models.category import Category
from src.schemas.category import CategoryCreate, CategoryUpdate


class CRUDCategory(CRUDBase[Category, CategoryCreate, CategoryUpdate]):
    def get_by_name(self, db: Session, *, name: str) -> Category | None:
        return db.query(Category).filter(Category.name == name).first()

    def get_multi_by_active(
        self, db: Session, *, is_active: bool = True, skip: int = 0, limit: int = 100
    ) -> List[Category]:
        return (
            db.query(self.model)
            .filter(Category.is_active == is_active)
            .offset(skip)
            .limit(limit)
            .all()
        )


category = CRUDCategory(Category)
