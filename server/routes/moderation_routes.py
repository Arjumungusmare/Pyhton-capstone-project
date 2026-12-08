from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from server.app.dependencies import get_db, get_current_user
from server.controllers.moderation_controller import (
    report_kudos,
    get_reports,
    resolve_reports,
    get_flags
)

router = APIRouter()


@router.post("/kudos/{kudos_id}/report")
def create_report(
    kudos_id: int,
    reason: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return report_kudos(db, kudos_id, current_user, reason)


@router.get("/moderation/reports")
def read_reports(
    status: str = "open",
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_reports(db, current_user, status)


@router.post("/moderation/reports/{report_id}/resolve")
def resolve_report(
    report_id: int,
    resolution: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return resolve_reports(db, report_id, current_user, resolution)


@router.get("/moderation/flags")
def read_flags(
    week_key: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_flags(db, current_user, week_key)