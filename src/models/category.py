from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship

from src.db.base_class import Base


class Category(Base):
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False, unique=True)
    description = Column(String)
    is_active = Column(Boolean(), default=True)
