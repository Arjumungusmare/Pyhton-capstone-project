
from fastapi import APIRouter

from app.controllers.kudos_controller import (
    create_kudos,
    get_kudos_budget
)

from app.schemas.kudos_schema import KudosCreate

router = APIRouter()

@router.post("/kudos")
def give_kudos(kudos: KudosCreate):
    response = create_kudos(kudos)
    return response


@router.get("/kudos/budget")
def check_budget():
    response = get_kudos_budget()
    return response
