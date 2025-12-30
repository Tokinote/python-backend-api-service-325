from typing import Optional

from sqlalchemy.orm import Session

from src.crud.base import CRUDBase
from src.models.permission import Permission
from src.schemas.permission import PermissionCreate, PermissionUpdate


class CRUDPermission(CRUDBase[Permission, PermissionCreate, PermissionUpdate]):
    def get_by_name(self, db: Session, *, name: str) -> Optional[Permission]:
        return db.query(Permission).filter(Permission.name == name).first()


permission = CRUDPermission(Permission)
