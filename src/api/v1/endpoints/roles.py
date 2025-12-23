from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src import crud, models, schemas
from src.api import dependencies

router = APIRouter()


@router.get("/", response_model=List[schemas.Role])
def read_roles(
    db: Session = Depends(dependencies.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Retrieve roles. Only available to superusers.
    """
    roles = crud.role.get_multi(db, skip=skip, limit=limit)
    return roles


@router.post("/", response_model=schemas.Role)
def create_role(
    *,
    db: Session = Depends(dependencies.get_db),
    role_in: schemas.RoleCreate,
    current_user: models.User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Create new role.
    """
    # If standard role name check is needed, we would add it here
    # role = crud.role.get_by_name(db, name=role_in.name)
    # if role:
    #     raise HTTPException(status_code=400, detail="Role already exists")
    role = crud.role.create(db, obj_in=role_in)
    return role


@router.get("/{id}", response_model=schemas.Role)
def read_role(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    current_user: models.User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Get role by ID.
    """
    role = crud.role.get(db=db, id=id)
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    return role


@router.put("/{id}", response_model=schemas.Role)
def update_role(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    role_in: schemas.RoleUpdate,
    current_user: models.User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Update a role.
    """
    role = crud.role.get(db=db, id=id)
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    role = crud.role.update(db=db, db_obj=role, obj_in=role_in)
    return role


@router.delete("/{id}", response_model=schemas.Role)
def delete_role(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    current_user: models.User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Delete a role.
    """
    role = crud.role.get(db=db, id=id)
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    role = crud.role.remove(db=db, id=id)
    return role
