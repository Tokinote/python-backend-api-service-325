# Import all the models, so that Base has them before being
# imported by Alembic
from src.db.base_class import Base  # noqa
from src.models.user import User  # noqa
from src.models.item import Item  # noqa
from src.models.audit_log import AuditLog  # noqa
from src.models.notification import Notification  # noqa
from src.models.role import Role  # noqa
from src.models.permission import Permission  # noqa
from src.models.tag import Tag  # noqa
from src.models.category import Category  # noqa
from src.models.comment import Comment  # noqa
