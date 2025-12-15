from typing import Optional
from pydantic import BaseModel


class RoleBase(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = True


class RoleCreate(RoleBase):
    name: str


class RoleUpdate(RoleBase):
    pass


class RoleInDBBase(RoleBase):
    id: int
    name: str

    class Config:
        orm_mode = True


class Role(RoleInDBBase):
    pass


class RoleInDB(RoleInDBBase):
    pass
