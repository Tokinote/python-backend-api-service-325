from sqlalchemy import Column, Integer, String

from src.db.base_class import Base


class Tag(Base):
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    color = Column(String, default="#000000")
    description = Column(String)
