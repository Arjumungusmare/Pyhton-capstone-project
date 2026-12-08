
from sqlalchemy.orm import Session
from fastapi import HTTPException

from server.models.user import User
from server.models.kudos import Kudos


def get_profile_data(
    session: Session,
    user_id: int
):
    user = (
        session.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    total_received = (
        session.query(Kudos)
        .filter(
            Kudos.receiver_id == user_id,
            Kudos.status == "visible"
        )
        .count()
    )

    total_given = (
        session.query(Kudos)
        .filter(
            Kudos.giver_id == user_id,
            Kudos.status == "visible"
        )
        .count()
    )

    return {
        "user_id": user.id,
        "name": user.name,
        "email": user.email,
        "campus": str(user.campus_id),
        "bio": getattr(user, "bio", None),
        "total_received": total_received,
        "total_given": total_given
    }


def update_profile_data(
    session: Session,
    user_id: int,
    profile_data
):
    
    user = (
        session.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if profile_data.name is not None:
        user.name = profile_data.name

    if profile_data.bio is not None:
        user.bio = profile_data.bio

    session.commit()
    session.refresh(user)

    return get_profile_data(
        session=session,
        user_id=user_id
    )
