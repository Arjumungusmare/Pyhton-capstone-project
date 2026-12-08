from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException

from server.models.kudos import Kudos
from server.models.user import User


def get_leaderboard(
    session: Session,
    campus_id: int | None = None,
    week: str | None = None
):
    query = (
        session.query(Kudos)
        .options(
            joinedload(Kudos.giver),
            joinedload(Kudos.receiver)
        )
        .filter(Kudos.status == "visible")
    )

    if week is not None:
        query = query.filter(Kudos.week_key == week)

    kudos_list = query.all()

    if campus_id is not None:
        kudos_list = [
            kudos for kudos in kudos_list
            if kudos.receiver.campus_id == campus_id
        ]

    leaderboard_data = {}

    pair_counts = {}

    for kudos in kudos_list:

        receiver_id = kudos.receiver_id
        giver_id = kudos.giver_id

        pair = (giver_id, receiver_id)

        pair_counts[pair] = pair_counts.get(pair, 0) + 1

        if pair_counts[pair] == 1:
            points = 1.0
        elif pair_counts[pair] == 2:
            points = 0.5
        else:
            points = 0.0

        if receiver_id not in leaderboard_data:
            leaderboard_data[receiver_id] = {
                "user_id": receiver_id,
                "name": kudos.receiver.name,
                "campus": str(kudos.receiver.campus_id),
                "total_points": 0.0,
                "givers": set(),
                "latest_received": kudos.created_at
            }

        data = leaderboard_data[receiver_id]

        
        data["total_points"] += points

        data["givers"].add(giver_id)

        if kudos.created_at > data["latest_received"]:
            data["latest_received"] = kudos.created_at

    result = []

    for data in leaderboard_data.values():
        result.append({
            "user_id": data["user_id"],
            "name": data["name"],
            "campus": data["campus"],
            "total_points": data["total_points"],
            "total_givers": len(data["givers"]),
            "latest_received": data["latest_received"]
        })

    result.sort(
        key=lambda item: (
            -item["total_points"],
            -item["total_givers"],
            item["latest_received"]
        )
    )

    for rank, item in enumerate(result, start=1):
        item["rank"] = rank
        item.pop("latest_received")

    return {
        "leaderboard": result
    }