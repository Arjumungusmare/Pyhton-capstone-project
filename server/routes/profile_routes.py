from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from server.app.database import get_db
# from server.controllers.profile_controller import (
#     get_profile_data,
#     update_profile_data
# )
from server.schemas.profile_schema import (
    ProfileResponse,
    ProfileUpdate
)


router = APIRouter(
    tags=["Profile"]
)


@router.get("/users/{user_id}/profile", response_model=ProfileResponse)
def read_profile(
    user_id: int,
    session: Session = Depends(get_db)
):

    profile = get_profile_data(
        session=session,
        user_id=user_id
    )

    return profile


@router.put("/profile/{user_id}", response_model=ProfileResponse)
def update_profile(
    user_id: int,
    profile_data: ProfileUpdate,
    session: Session = Depends(get_db)
):

    updated_profile = update_profile_data(
        session=session,
        user_id=user_id,
        profile_data=profile_data
    )

    return updated_profile