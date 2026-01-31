from typing import Any, List, Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src import crud, models, schemas
from src.api import dependencies

router = APIRouter()


@router.get("/", response_model=List[schemas.Comment])
def read_comments(
    db: Session = Depends(dependencies.get_db),
    skip: int = 0,
    limit: int = 100,
    item_id: Optional[int] = None,
) -> Any:
    """
    Retrieve comments. Optionally filter by item_id.
    """
    if item_id:
        comments = crud.comment.get_multi_by_item(db=db, item_id=item_id, skip=skip, limit=limit)
    else:
        comments = crud.comment.get_multi(db, skip=skip, limit=limit)
    return comments


@router.post("/", response_model=schemas.Comment)
def create_comment(
    *,
    db: Session = Depends(dependencies.get_db),
    comment_in: schemas.CommentCreate,
    current_user: models.User = Depends(dependencies.get_current_active_user),
) -> Any:
    """
    Create new comment.
    """
    item = crud.item.get(db=db, id=comment_in.item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
        
    comment = crud.comment.create_with_author(
        db=db, obj_in=comment_in, author_id=current_user.id
    )
    return comment


@router.get("/{id}", response_model=schemas.Comment)
def read_comment(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
) -> Any:
    """
    Get comment by ID.
    """
    comment = crud.comment.get(db=db, id=id)
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    return comment


@router.put("/{id}", response_model=schemas.Comment)
def update_comment(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    comment_in: schemas.CommentUpdate,
    current_user: models.User = Depends(dependencies.get_current_active_user),
) -> Any:
    """
    Update a comment.
    """
    comment = crud.comment.get(db=db, id=id)
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    if not current_user.is_superuser and (comment.author_id != current_user.id):
        raise HTTPException(status_code=403, detail="Not enough permissions")
        
    comment = crud.comment.update(db=db, db_obj=comment, obj_in=comment_in)
    return comment


@router.delete("/{id}", response_model=schemas.Comment)
def delete_comment(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    current_user: models.User = Depends(dependencies.get_current_active_user),
) -> Any:
    """
    Delete a comment.
    """
    comment = crud.comment.get(db=db, id=id)
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    if not current_user.is_superuser and (comment.author_id != current_user.id):
        raise HTTPException(status_code=403, detail="Not enough permissions")
        
    comment = crud.comment.remove(db=db, id=id)
    return comment
