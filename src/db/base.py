# Import all the models, so that Base has them before being
# imported by Alembic for autogenerating migrations
from src.db.base_class import Base  # noqa
from src.models.user import User  # noqa
