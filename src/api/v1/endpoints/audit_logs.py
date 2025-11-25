from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src import crud, models, schemas
from src.api import dependencies

router = APIRouter()


@router.get("/", response_model=List[schemas.AuditLog])
def read_audit_logs(
    db: Session = Depends(dependencies.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Retrieve audit logs (Superuser only).
    """
    logs = crud.audit_log.get_multi(db, skip=skip, limit=limit)
    return logs


@router.get("/{id}", response_model=schemas.AuditLog)
def read_audit_log(
    *,
    db: Session = Depends(dependencies.get_db),
    id: int,
    current_user: models.User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Get a specific audit log by ID.
    """
    log = crud.audit_log.get(db=db, id=id)
    if not log:
        raise HTTPException(status_code=404, detail="Audit log not found")
    return log
