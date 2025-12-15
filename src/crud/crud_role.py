from typing import Optional
from sqlalchemy.orm import Session

from src.crud.base import CRUDBase
from src.models.role import Role
from src.schemas.role import RoleCreate, RoleUpdate


class CRUDRole(CRUDBase[Role, RoleCreate, RoleUpdate]):
    def get_by_name(self, db: Session, *, name: str) -> Optional[Role]:
        return db.query(self.model).filter(self.model.name == name).first()


role = CRUDRole(Role)
