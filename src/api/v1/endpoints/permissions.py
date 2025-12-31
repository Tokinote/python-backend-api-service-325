from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src import crud, models, schemas
from src.api import dependencies

router = APIRouter()


@router.get("/", response_model=List[schemas.Permission])
def read_permissions(
    db: Session = Depends(dependencies.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Retrieve permissions. Only accessible by superusers.
    """
    permissions = crud.permission.get_multi(db, skip=skip, limit=limit)
    return permissions


@router.post("/", response_model=schemas.Permission)
def create_permission(
    *,
    db: Session = Depends(dependencies.get_db),
    permission_in: schemas.PermissionCreate,
    current_user: models.User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Create new permission. Only accessible by superusers.
    """
    permission = crud.permission.create(db, obj_in=permission_in)
    return permission


@router.put("/{id}", response_model=schemas.Permission)
def update_permission(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    permission_in: schemas.PermissionUpdate,
    current_user: models.User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Update a permission.
    """
    permission = crud.permission.get(db, id=id)
    if not permission:
        raise HTTPException(status_code=404, detail="Permission not found")
    permission = crud.permission.update(db, db_obj=permission, obj_in=permission_in)
    return permission


@router.get("/{id}", response_model=schemas.Permission)
def read_permission(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    current_user: models.User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Get permission by ID.
    """
    permission = crud.permission.get(db, id=id)
    if not permission:
        raise HTTPException(status_code=404, detail="Permission not found")
    return permission


@router.delete("/{id}", response_model=schemas.Permission)
def delete_permission(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    current_user: models.User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Delete a permission.
    """
    permission = crud.permission.get(db, id=id)
    if not permission:
        raise HTTPException(status_code=404, detail="Permission not found")
    permission = crud.permission.remove(db, id=id)
    return permission
