from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from server.app.database import get_db
# from server.controllers.leaderboard_controller import get_leaderboard_data
from server.schemas.leaderboard_schema import LeaderboardListResponse


router = APIRouter(
    prefix="/leaderboard",
    tags=["Leaderboard"]
)


@router.get("/", response_model=LeaderboardListResponse)
def read_leaderboard(
    type: str = Query(default="received", pattern="^(received|given)$"),
    week: str | None = None,
    campus_id: int | None = None,
    tag: str | None = None,
    limit: int = Query(default=10, ge=1, le=100),
    session: Session = Depends(get_db)
):

    leaderboard = get_leaderboard_data(
        session=session,
        type=type,
        week=week,
        campus_id=campus_id,
        tag=tag,
        limit=limit
    )

    return {
        "leaderboard": leaderboard
    }