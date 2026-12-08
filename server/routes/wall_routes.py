
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from server.app.database import get_db
from server.controllers.wall_controller import get_wall_kudos
from server.schemas.wall_schema import WallListResponse


router = APIRouter(
    prefix="/wall",
    tags=["Wall"]
)


@router.get("/", response_model=WallListResponse)
def read_wall(
    campus_id: int | None = Query(default=None),
    tag: str | None = Query(default=None),
    week: str | None = Query(default=None),
    receiver_id: int | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    session: Session = Depends(get_db)
):
    """
    Get Kudos Wall with optional filters and pagination.
    """

    return get_wall_kudos(
        session=session,
        campus_id=campus_id,
        tag=tag,
        week=week,
        receiver_id=receiver_id,
        page=page,
        page_size=page_size
    )
