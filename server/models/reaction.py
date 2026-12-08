from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship

from server.app.database import Base


class Reaction(Base):
    __tablename__ = "reactions"

    id = Column(Integer, primary_key=True, index=True)

    kudos_id = Column(
        Integer,
        ForeignKey("kudos.id"),
        nullable=False
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    reaction_type = Column(String(20), nullable=False)

    __table_args__ = (
        UniqueConstraint(
            "kudos_id",
            "user_id",
            name="unique_user_reaction_per_kudos"
        ),
    )