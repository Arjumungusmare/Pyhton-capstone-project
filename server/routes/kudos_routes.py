
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from controllers.kudos_controller import (
    create_kudos,
    get_kudos_budget
)

from schemas.kudos_schema import KudosCreate

from app.dependencies import get_db, get_current_user


router = APIRouter()


@router.post("/kudos")
def give_kudos(
    kudos: KudosCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    response = create_kudos(db, current_user, kudos)
    return response


@router.get("/kudos/budget")
def check_budget(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    response = get_kudos_budget(db, current_user)
    return response
