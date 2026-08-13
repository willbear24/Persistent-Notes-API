# Create a Note SQLAlchemy model with:
# id (integer, primary key)
# title (string, max 200, required)
# content (text, required)
# category (string, max 50, optional)
# is_pinned (boolean, default False)
# created_at (datetime, auto-generated)

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from app.database import Base

class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    content = Column(String, nullable=False)
    category = Column(String(50), nullable=True)
    is_pinned = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())
