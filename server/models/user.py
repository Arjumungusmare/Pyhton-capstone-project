from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

<<<<<<< HEAD
from server.app.database import Base
=======
from app.database import Base
>>>>>>> origin/kumkum


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(
        String(255),
        unique=True,
        nullable=False,
        index=True
    )

    password_hash = Column(
        String,
        nullable=False
    )

    role = Column(
        String(20),
        nullable=False,
        default="member"
    )

    campus_id = Column(
        Integer,
        ForeignKey("campuses.id"),
        nullable=False
    )

    discord_id = Column(
        String(100),
        unique=True,
        nullable=True
    )

    is_active = Column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    kudos_given = relationship(
        "Kudos",
        foreign_keys="Kudos.giver_id",
        back_populates="giver"
    )

    kudos_received = relationship(
        "Kudos",
        foreign_keys="Kudos.receiver_id",
        back_populates="receiver"
    )