from sqlalchemy.orm import Session, joinedload, selectinload
from sqlalchemy import func, or_, and_

from server.models.kudos import Kudos
from server.models.user import User
from server.models.tag import Tag
from server.models.reaction import Reaction


def get_wall_kudos(
    session: Session,
    campus_id: int | None = None,
    tag: str | None = None,
    week: str | None = None,
    receiver_id: int | None = None,
    page: int = 1,
    page_size: int = 20
):

    # 1. Show only visible Kudos
    filters = [Kudos.status == "visible"]

    # 2. Filter by campus
    if campus_id is not None:
        filters.append(
            or_(
                Kudos.giver.has(User.campus_id == campus_id),
                Kudos.receiver.has(User.campus_id == campus_id)
            )
        )

    # 3. Filter by tag
    if tag is not None:
        filters.append(
            Kudos.tags.any(
                and_(
                    Tag.name == tag,
                    Tag.is_active.is_(True)
                )
            )
        )

    # 4. Filter by week
    if week is not None:
        filters.append(Kudos.week_key == week)

    # 5. Filter by receiver
    if receiver_id is not None:
        filters.append(Kudos.receiver_id == receiver_id)

    # 6. Count total matching Kudos
    total = (
        session.query(func.count(Kudos.id))
        .filter(*filters)
        .scalar()
    )

    # 7. Fetch Kudos with related user and tag data
    kudos_list = (
        session.query(Kudos)
        .options(
            joinedload(Kudos.giver),
            joinedload(Kudos.receiver),
            selectinload(Kudos.tags)
        )
        .filter(*filters)
        .order_by(Kudos.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    # 8. Prepare response data
    result = []

    for kudos in kudos_list:

        reaction_data = (
            session.query(
                Reaction.reaction_type,
                func.count(Reaction.id)
            )
            .filter(Reaction.kudos_id == kudos.id)
            .group_by(Reaction.reaction_type)
            .all()
        )

        reaction_counts = {
            "clap": 0,
            "fire": 0,
            "bulb": 0,
            "heart": 0
        }

        for reaction_type, count in reaction_data:
            if reaction_type in reaction_counts:
                reaction_counts[reaction_type] = count

        result.append({
            "id": kudos.id,
            "giver_name": kudos.giver.name,
            "receiver_name": kudos.receiver.name,
            "message": kudos.message,
            "tags": [item.name for item in kudos.tags],
            "created_at": kudos.created_at,
            "reaction_counts": reaction_counts
        })

    # 9. Return data according to WallListResponse
    return {
        "kudos": result,
        "total": total,
        "page": page,
        "page_size": page_size
    }