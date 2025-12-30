from typing import Optional

from pydantic import BaseModel


class PermissionBase(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class PermissionCreate(PermissionBase):
    name: str


class PermissionUpdate(PermissionBase):
    pass


class PermissionInDBBase(PermissionBase):
    id: int
    name: str

    class Config:
        from_attributes = True


class Permission(PermissionInDBBase):
    pass


class PermissionInDB(PermissionInDBBase):
    pass
