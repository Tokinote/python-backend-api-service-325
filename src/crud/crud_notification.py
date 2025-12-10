from typing import List
from sqlalchemy.orm import Session

from src.crud.base import CRUDBase
from src.models.notification import Notification
from src.schemas.notification import NotificationCreate, NotificationUpdate


class CRUDNotification(CRUDBase[Notification, NotificationCreate, NotificationUpdate]):
    def get_multi_by_user(
        self, db: Session, *, user_id: int, skip: int = 0, limit: int = 100
    ) -> List[Notification]:
        return (
            db.query(self.model)
            .filter(Notification.user_id == user_id)
            .order_by(Notification.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def mark_as_read(
        self, db: Session, *, db_obj: Notification
    ) -> Notification:
        db_obj.is_read = True
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_unread_count(self, db: Session, *, user_id: int) -> int:
        return (
            db.query(self.model)
            .filter(Notification.user_id == user_id, Notification.is_read == False)
            .count()
        )


notification = CRUDNotification(Notification)
