from typing import Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel


class AuditLogBase(BaseModel):
    action: str
    entity: str
    entity_id: Optional[int] = None
    changes: Optional[Dict[str, Any]] = None
    ip_address: Optional[str] = None


class AuditLogCreate(AuditLogBase):
    user_id: Optional[int] = None


class AuditLogUpdate(AuditLogBase):
    pass


class AuditLogInDBBase(AuditLogBase):
    id: int
    user_id: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True


class AuditLog(AuditLogInDBBase):
    pass


class AuditLogList(BaseModel):
    total: int
    items: list[AuditLog]
