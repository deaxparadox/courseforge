import uuid

from sqlalchemy import (
    Column, 
    DateTime, 
    func,
    Integer, 
    String, 
    Sequence
)
from sqlalchemy.dialects.postgresql import JSONB

from .database import Base


class Users(Base):
    __tablename__ = 'users'
    
    id = Column(String, primary_key=True, default=str(uuid.uuid4))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    email = Column(String, unique=True)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    
class Messages(Base):
    __tablename__ = 'messages'
    
    id = Column(
        Integer, 
        primary_key=True, 
        autoincrement=True
    )
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    message = Column(JSONB)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())