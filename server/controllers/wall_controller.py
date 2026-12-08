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

    filters = [Kudos.status == "visible"]

    if campus_id is not None:
        filters.append(
            or_(
                Kudos.giver.has(User.campus_id == campus_id),
                Kudos.receiver.has(User.campus_id == campus_id)
            )
        )

    if tag is not None:
        filters.append(
            Kudos.tags.any(
                and_(
                    Tag.name == tag,
                    Tag.is_active.is_(True)
                )
            )
        )

    if week is not None:
        filters.append(Kudos.week_key == week)

    if receiver_id is not None:
        filters.append(Kudos.receiver_id == receiver_id)

    total = (
        session.query(func.count(Kudos.id))
        .filter(*filters)
        .scalar()
    )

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