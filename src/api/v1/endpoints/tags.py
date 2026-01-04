from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src import models, schemas
from src.api import dependencies
from src.crud.crud_tag import tag as crud_tag

router = APIRouter()


@router.get("/", response_model=List[schemas.Tag])
def read_tags(
    db: Session = Depends(dependencies.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(dependencies.get_current_active_user),
) -> Any:
    """
    Retrieve tags.
    """
    tags = crud_tag.get_multi(db, skip=skip, limit=limit)
    return tags


@router.post("/", response_model=schemas.Tag)
def create_tag(
    *,
    db: Session = Depends(dependencies.get_db),
    tag_in: schemas.TagCreate,
    current_user: models.User = Depends(dependencies.get_current_active_user),
) -> Any:
    """
    Create new tag.
    """
    tag = crud_tag.create(db=db, obj_in=tag_in)
    return tag


@router.put("/{id}", response_model=schemas.Tag)
def update_tag(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    tag_in: schemas.TagUpdate,
    current_user: models.User = Depends(dependencies.get_current_active_user),
) -> Any:
    """
    Update a tag.
    """
    tag = crud_tag.get(db=db, id=id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    tag = crud_tag.update(db=db, db_obj=tag, obj_in=tag_in)
    return tag


@router.get("/{id}", response_model=schemas.Tag)
def read_tag(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    current_user: models.User = Depends(dependencies.get_current_active_user),
) -> Any:
    """
    Get tag by ID.
    """
    tag = crud_tag.get(db=db, id=id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    return tag


@router.delete("/{id}", response_model=schemas.Tag)
def delete_tag(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    current_user: models.User = Depends(dependencies.get_current_active_user),
) -> Any:
    """
    Delete a tag.
    """
    tag = crud_tag.get(db=db, id=id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    tag = crud_tag.remove(db=db, id=id)
    return tag
