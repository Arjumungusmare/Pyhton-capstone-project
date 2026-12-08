from fastapi import HTTPException
from sqlalchemy import or_, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import aliased

from server.models.kudos import Kudos
from server.models.report import Report
from server.models.user import User


def report_kudos(db, kudos_id, current_user, reason):
    kudos = db.query(Kudos).filter(
        Kudos.id == kudos_id
    ).first()

    if not kudos:
        raise HTTPException(status_code=404, detail="Kudos not found")

    if kudos.status != "visible":
        raise HTTPException(status_code=400, detail="Kudos is not visible")

    if not reason or not reason.strip():
        raise HTTPException(status_code=400, detail="Reason is required")

    existing_report = db.query(Report).filter(
        Report.kudos_id == kudos_id,
        Report.reporter_id == current_user.id
    ).first()

    if existing_report:
        raise HTTPException(
            status_code=409,
            detail="You have already reported this kudos"
        )

    new_report = Report(
        kudos_id=kudos_id,
        reporter_id=current_user.id,
        reason=reason.strip(),
        status="open"
    )

    db.add(new_report)

    try:
        db.commit()
        db.refresh(new_report)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="You have already reported this kudos"
        )

    total_reports = db.query(func.count(Report.id)).filter(
        Report.kudos_id == kudos_id
    ).scalar()

    if total_reports >= 3:
        kudos.status = "hidden"
        kudos.hidden_reason = "Automatically hidden after 3 reports"
        db.commit()

    return {
        "message": "Kudos reported successfully",
        "report_id": new_report.id,
        "total_reports": total_reports
    }


def get_reports(db, current_user, status="open"):

    if current_user.role not in ["campus_admin", "org_admin"]:
        raise HTTPException(status_code=403, detail="Not allowed")

    if status not in ["open", "resolved"]:
        raise HTTPException(status_code=400, detail="Invalid report status")

    giver = aliased(User)
    receiver = aliased(User)

    query = (
        db.query(Report)
        .join(Kudos, Report.kudos_id == Kudos.id)
        .join(giver, Kudos.giver_id == giver.id)
        .join(receiver, Kudos.receiver_id == receiver.id)
        .filter(Report.status == status)
    )

    if current_user.role == "campus_admin":
        query = query.filter(
            or_(
                giver.campus_id == current_user.campus_id,
                receiver.campus_id == current_user.campus_id
            )
        )

    return query.all()


def resolve_reports(db, report_id, current_user, resolution):

    if current_user.role not in ["campus_admin", "org_admin"]:
        raise HTTPException(status_code=403, detail="Not allowed")

    if resolution not in ["hide", "restore", "dismiss"]:
        raise HTTPException(status_code=400, detail="Invalid resolution")

    report = db.query(Report).filter(
        Report.id == report_id
    ).first()

    if not report:
        raise HTTPException(status_code=404, detail="Report not found")

    if report.status == "resolved":
        raise HTTPException(status_code=400, detail="Report already resolved")

    kudos = db.query(Kudos).filter(
        Kudos.id == report.kudos_id
    ).first()

    if not kudos:
        raise HTTPException(status_code=404, detail="Kudos not found")

    if current_user.role == "campus_admin":

        giver = db.query(User).filter(
            User.id == kudos.giver_id
        ).first()

        receiver = db.query(User).filter(
            User.id == kudos.receiver_id
        ).first()

        if not giver or not receiver:
            raise HTTPException(status_code=404, detail="User not found")

        if (
            giver.campus_id != current_user.campus_id
            and receiver.campus_id != current_user.campus_id
        ):
            raise HTTPException(
                status_code=403,
                detail="You cannot resolve this report"
            )

    if resolution == "hide":
        kudos.status = "hidden"

    elif resolution == "restore":
        kudos.status = "visible"
        kudos.hidden_reason = None

    report.status = "resolved"
    report.resolution = resolution
    report.resolved_by = current_user.id

    db.commit()
    db.refresh(report)

    return {
        "message": "Report resolved successfully",
        "report_id": report.id,
        "resolution": resolution
    }


def get_flags(db, current_user, week_key):

    if current_user.role not in ["campus_admin", "org_admin"]:
        raise HTTPException(status_code=403, detail="Not allowed")

    giver = aliased(User)
    receiver = aliased(User)

    query = (
        db.query(
            Kudos.giver_id,
            Kudos.receiver_id,
            func.count(Kudos.id).label("total_kudos")
        )
        .join(giver, Kudos.giver_id == giver.id)
        .join(receiver, Kudos.receiver_id == receiver.id)
        .filter(
            Kudos.week_key == week_key,
            Kudos.status == "visible"
        )
        .group_by(Kudos.giver_id, Kudos.receiver_id)
        .having(func.count(Kudos.id) >= 2)
    )

    if current_user.role == "campus_admin":
        query = query.filter(
            or_(
                giver.campus_id == current_user.campus_id,
                receiver.campus_id == current_user.campus_id
            )
        )

    results = query.all()

    flags = []

    for item in results:

        if item.giver_id >= item.receiver_id:
            continue

        reverse_pair = next(
            (
                other for other in results
                if other.giver_id == item.receiver_id
                and other.receiver_id == item.giver_id
            ),
            None
        )

        if reverse_pair:
            flags.append({
                "giver_id": item.giver_id,
                "receiver_id": item.receiver_id,
                "total_kudos": item.total_kudos,
                "reverse_total_kudos": reverse_pair.total_kudos
            })

    return flags