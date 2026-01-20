from sqlalchemy import Column, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship

from src.db.base_class import Base


class Comment(Base):
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    item_id = Column(Integer, ForeignKey("item.id", ondelete="CASCADE"), nullable=False)
    author_id = Column(Integer, ForeignKey("user.id", ondelete="CASCADE"), nullable=False)

    item = relationship("Item", back_populates="comments")
    author = relationship("User", back_populates="comments")
