from typing import List, Optional

from sqlalchemy.orm import Session

from src.crud.base import CRUDBase
from src.models.tag import Tag
from src.schemas.tag import TagCreate, TagUpdate


class CRUDTag(CRUDBase[Tag, TagCreate, TagUpdate]):
    def get_by_name(self, db: Session, *, name: str) -> Optional[Tag]:
        return db.query(Tag).filter(Tag.name == name).first()

    def get_multi_by_color(
        self, db: Session, *, color: str, skip: int = 0, limit: int = 100
    ) -> List[Tag]:
        return (
            db.query(Tag)
            .filter(Tag.color == color)
            .offset(skip)
            .limit(limit)
            .all()
        )


tag = CRUDTag(Tag)
