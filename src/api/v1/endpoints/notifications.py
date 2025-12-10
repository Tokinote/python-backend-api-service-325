from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src import crud, models, schemas
from src.api import dependencies

router = APIRouter()


@router.get("/", response_model=List[schemas.Notification])
def read_notifications(
    db: Session = Depends(dependencies.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(dependencies.get_current_active_user),
) -> Any:
    """
    Retrieve notifications for the current user.
    """
    notifications = crud.notification.get_multi_by_user(
        db=db, user_id=current_user.id, skip=skip, limit=limit
    )
    return notifications


@router.put("/{id}/read", response_model=schemas.Notification)
def mark_notification_as_read(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    current_user: models.User = Depends(dependencies.get_current_active_user),
) -> Any:
    """
    Mark a specific notification as read.
    """
    notification = crud.notification.get(db=db, id=id)
    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")
    if notification.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    notification = crud.notification.mark_as_read(db=db, db_obj=notification)
    return notification


@router.get("/unread-count", response_model=int)
def get_unread_notification_count(
    db: Session = Depends(dependencies.get_db),
    current_user: models.User = Depends(dependencies.get_current_active_user),
) -> Any:
    """
    Get the count of unread notifications for the current user.
    """
    return crud.notification.get_unread_count(db=db, user_id=current_user.id)
