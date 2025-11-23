from sqlalchemy.orm import Session
from typing import List, Optional
from src.crud.base import CRUDBase
from src.models.audit_log import AuditLog
from src.schemas.audit_log import AuditLogCreate, AuditLogUpdate


class CRUDAuditLog(CRUDBase[AuditLog, AuditLogCreate, AuditLogUpdate]):
    def get_by_user(self, db: Session, *, user_id: int, skip: int = 0, limit: int = 100) -> List[AuditLog]:
        return db.query(self.model).filter(self.model.user_id == user_id).order_by(self.model.created_at.desc()).offset(skip).limit(limit).all()

    def get_by_entity(self, db: Session, *, entity: str, entity_id: Optional[int] = None, skip: int = 0, limit: int = 100) -> List[AuditLog]:
        query = db.query(self.model).filter(self.model.entity == entity)
        if entity_id is not None:
            query = query.filter(self.model.entity_id == entity_id)
        return query.order_by(self.model.created_at.desc()).offset(skip).limit(limit).all()


audit_log = CRUDAuditLog(AuditLog)
