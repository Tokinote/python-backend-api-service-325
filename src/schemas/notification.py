from typing import Optional
from datetime import datetime
from pydantic import BaseModel, ConfigDict


# Shared properties
class NotificationBase(BaseModel):
    title: Optional[str] = None
    message: Optional[str] = None
    is_read: Optional[bool] = False


# Properties to receive on creation
class NotificationCreate(NotificationBase):
    title: str
    message: str
    user_id: int


# Properties to receive on update
class NotificationUpdate(NotificationBase):
    is_read: Optional[bool] = None


# Properties shared by models stored in DB
class NotificationInDBBase(NotificationBase):
    id: int
    user_id: int
    title: str
    message: str
    is_read: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Properties to return to client
class Notification(NotificationInDBBase):
    pass


# Properties stored in DB
class NotificationInDB(NotificationInDBBase):
    pass
