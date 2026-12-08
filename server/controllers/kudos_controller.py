
from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text, bindparam

from utils.week_helpers import get_current_week, get_next_reset

TOTAL_BUDGET = 5


def get_kudos_budget(db: Session, current_user):

    week_key = get_current_week()

    result = db.execute(
        text("""
            SELECT COUNT(*)
            FROM kudos
            WHERE giver_id = :giver_id
            AND week_key = :week_key
            AND status != 'withdrawn'
        """),
        {
            "giver_id": current_user.id,
            "week_key": week_key
        }
    )

    used = result.scalar() or 0

    remaining = TOTAL_BUDGET - used

    reset_time = get_next_reset()

    return {
        "total_budget": TOTAL_BUDGET,
        "used": used,
        "remaining": remaining,
        "week_key": week_key,
        "resets_at": reset_time.isoformat()
    }


# Create new kudos
def create_kudos(
    db: Session,
    current_user,
    kudos_data
):

    try:
        week_key = get_current_week()

        # Step 1: Lock giver's user row
        db.execute(
            text("""
                SELECT id
                FROM users
                WHERE id = :user_id
                FOR UPDATE
            """),
            {"user_id": current_user.id}
        )

        # Step 2: Check receiver
        receiver = db.execute(
            text("""
                SELECT id
                FROM users
                WHERE id = :receiver_id
                AND is_active = TRUE
            """),
            {"receiver_id": kudos_data.receiver_id}
        ).fetchone()

        if receiver is None:
            raise HTTPException(
                status_code=404,
                detail="Receiver not found or inactive"
            )

        # Step 3: Prevent self-kudos
        if current_user.id == kudos_data.receiver_id:
            raise HTTPException(
                status_code=422,
                detail="You cannot give kudos to yourself"
            )

        # Step 4: Validate message
        if not 10 <= len(kudos_data.message) <= 280:
            raise HTTPException(
                status_code=422,
                detail="Message must contain 10 to 280 characters"
            )

        # Step 5: Validate tags
        tag_ids = kudos_data.tag_ids

        if not 1 <= len(tag_ids) <= 3:
            raise HTTPException(
                status_code=422,
                detail="Select between 1 and 3 tags"
            )

        if len(tag_ids) != len(set(tag_ids)):
            raise HTTPException(
                status_code=422,
                detail="Duplicate tags are not allowed"
            )

        tag_query = text("""
            SELECT id
            FROM tags
            WHERE id IN :tag_ids
            AND is_active = TRUE
        """).bindparams(
            bindparam("tag_ids", expanding=True)
        )

        active_tags = db.execute(
            tag_query,
            {"tag_ids": tag_ids}
        ).fetchall()

        if len(active_tags) != len(tag_ids):
            raise HTTPException(
                status_code=422,
                detail="One or more tags are invalid or inactive"
            )

        # Step 6: Check weekly budget
        budget = get_kudos_budget(db, current_user)

        if budget["remaining"] <= 0:
            raise HTTPException(
                status_code=409,
                detail="Weekly kudos budget exceeded"
            )

        # Step 7: Check giver-receiver limit
        pair_count = db.execute(
            text("""
                SELECT COUNT(*)
                FROM kudos
                WHERE giver_id = :giver_id
                AND receiver_id = :receiver_id
                AND week_key = :week_key
                AND status != 'withdrawn'
            """),
            {
                "giver_id": current_user.id,
                "receiver_id": kudos_data.receiver_id,
                "week_key": week_key
            }
        ).scalar() or 0

        if pair_count >= 2:
            raise HTTPException(
                status_code=409,
                detail="You can give only 2 kudos to the same person per week"
            )

        # Step 8: Insert kudos
        new_kudos = db.execute(
            text("""
                INSERT INTO kudos
                (giver_id, receiver_id, message, week_key, status)
                VALUES
                (:giver_id, :receiver_id, :message, :week_key, 'visible')
                RETURNING id, giver_id, receiver_id,
                          message, week_key, status
            """),
            {
                "giver_id": current_user.id,
                "receiver_id": kudos_data.receiver_id,
                "message": kudos_data.message,
                "week_key": week_key
            }
        ).mappings().one()

        kudos_id = new_kudos["id"]

        # Step 9: Connect kudos with tags
        for tag_id in tag_ids:
            db.execute(
                text("""
                    INSERT INTO kudos_tags (kudos_id, tag_id)
                    VALUES (:kudos_id, :tag_id)
                """),
                {
                    "kudos_id": kudos_id,
                    "tag_id": tag_id
                }
            )

        # Step 10: Create notification
        db.execute(
            text("""
                INSERT INTO notifications
                (user_id, kudos_id, kind, is_read)
                VALUES
                (:user_id, :kudos_id, 'kudos_received', FALSE)
            """),
            {
                "user_id": kudos_data.receiver_id,
                "kudos_id": kudos_id
            }
        )

        # Step 11: Save changes
        db.commit()

        return {
            "message": "Kudos successfully created",
            "kudos": dict(new_kudos),
            "remaining": budget["remaining"] - 1
        }

    except HTTPException:
        db.rollback()
        raise

    except Exception:
        db.rollback()
        raise
