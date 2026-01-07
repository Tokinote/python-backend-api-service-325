from src.crud.crud_audit_log import audit_log
from src.crud.crud_item import item
from src.crud.crud_notification import notification
from src.crud.crud_permission import permission
from src.crud.crud_role import role
from src.crud.crud_tag import tag
from src.crud.crud_user import user

# Expose all CRUD instances at the package level for clean imports
__all__ = [
    "audit_log",
    "item",
    "notification",
    "permission",
    "role",
    "tag",
    "user",
]
