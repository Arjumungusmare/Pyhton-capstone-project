
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")


def get_current_week():
    today = datetime.now(IST)
    return today.strftime("%G-W%V")


def get_next_reset():
    now = datetime.now(IST)

    days_until_monday = (7 - now.weekday()) % 7

    if days_until_monday == 0:
        days_until_monday = 7

    next_monday = now.replace(
        hour=0,
        minute=0,
        second=0,
        microsecond=0
    ) + timedelta(days=days_until_monday)

    return next_monday
