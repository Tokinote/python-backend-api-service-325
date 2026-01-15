from sqlalchemy import Column, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship
from src.db.base_class import Base


class Comment(Base):
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    item_id = Column(Integer, ForeignKey("item.id"), nullable=False)
    author_id = Column(Integer, ForeignKey("user.id"), nullable=False)

    item = relationship("Item")
    author = relationship("User")
