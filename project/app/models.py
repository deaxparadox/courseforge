import enum
import uuid

from sqlalchemy import (
    Column, 
    DateTime,
    Enum,
    ForeignKey, 
    func,
    Integer, 
    String, 
    Sequence
)
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import JSONB

from .database import Base


class MessageRole(enum.Enum):
    USER = "user"
    ASSISTANT = "assistant"


class Users(Base):
    __tablename__ = 'users'
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    email = Column(String, unique=True)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())    
    # one-to-many relationship
    # messages = relationship("Messages", back_populates="user", cascade="all, delete-orphan")
    # sessions = relationship("Sessions", back_populates="session", cascade="all, delete-orphan")
    
class Messages(Base):
    __tablename__ = 'messages'
    
    id = Column(
        Integer, 
        primary_key=True, 
        autoincrement=True
    )
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    message = Column(JSONB)
    session_id = Column(String, ForeignKey("sessions.id", ondelete="CASCADE"), nullable=True)
    # session = relationship("Sessions", back_populates="message")
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    # foreign key to users.id
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=True)
    # many-to-one relationship
    # user = relationship("Users", back_populates="messages")
    
    
class Sessions(Base):
    __tablename__ = 'sessions'
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    # message = relationship("Messages", back_populates="session", cascade="all, delete-orphan")
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=True)
    # user = relationship("Users", back_populates="sessions")