from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src import crud, models, schemas
from src.api import dependencies

router = APIRouter()


@router.get("/item/{item_id}", response_model=List[schemas.Comment])
def read_comments_by_item(
    item_id: int,
    db: Session = Depends(dependencies.get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve comments for a specific item.
    """
    comments = crud.comment.get_multi_by_item(db=db, item_id=item_id, skip=skip, limit=limit)
    return comments


@router.post("/item/{item_id}", response_model=schemas.Comment)
def create_comment_for_item(
    *,
    db: Session = Depends(dependencies.get_db),
    item_id: int,
    comment_in: schemas.CommentCreate,
    current_user: models.User = Depends(dependencies.get_current_active_user),
) -> Any:
    """
    Create new comment for an item.
    """
    item = crud.item.get(db=db, id=item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    # FIX: Pass item_id which was missing in the previous version causing IntegrityError
    comment = crud.comment.create_with_author(
        db=db, obj_in=comment_in, author_id=current_user.id, item_id=item_id
    )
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
    if not crud.user.is_superuser(current_user) and (comment.author_id != current_user.id):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    comment = crud.comment.remove(db=db, id=id)
    return comment
