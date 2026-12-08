
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class Kudos(BaseModel):
    id: Optional[int] = None
    giver_id: int
    receiver_id: int
    message: str 
    tags: List[str] 
    week_key: str
    status: str = "visible"
    hidden_reason: Optional[str] = None
    created_at: Optional[datetime] = None

from sqlalchemy import (
    Column,
    Integer,
    Text,
    String,
    DateTime,
    ForeignKey
)
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.database import Base


class Kudos(Base):
    __tablename__ = "kudos"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    giver_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    receiver_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    message = Column(
        Text,
        nullable=False
    )

    week_key = Column(
        String(10),
        nullable=False,
        index=True
    )

    status = Column(
        String(20),
        nullable=False,
        default="visible"
    )

    hidden_reason = Column(
        Text,
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    giver = relationship(
        "User",
        foreign_keys=[giver_id],
        back_populates="kudos_given"
    )

    receiver = relationship(
        "User",
        foreign_keys=[receiver_id],
        back_populates="kudos_received"
    )

