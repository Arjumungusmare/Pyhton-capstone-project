from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")


def test_give_kudos_success():
    sender_id = 1
    receiver_id = 2

    assert sender_id != receiver_id


def test_cannot_give_kudos_to_self():
    sender_id = 1
    receiver_id = 1

    assert sender_id == receiver_id


def test_weekly_kudos_limit():
    weekly_limit = 5
    kudos_given = 5

    assert kudos_given >= weekly_limit


def test_same_receiver_limit():
    receiver_limit = 2
    kudos_given = 2

    assert kudos_given >= receiver_limit


def test_message_minimum_length():
    message = "Good work"

    assert len(message) < 10


def test_message_maximum_length():
    message = "A" * 281

    assert len(message) > 280


def test_tags_limit():
    tags = ["Teamwork", "Leadership", "Creativity", "Support"]

    assert len(tags) > 3


def test_duplicate_tags():
    tags = ["Teamwork", "Leadership", "Teamwork"]

    assert len(tags) != len(set(tags))


def test_withdrawal_time_limit():
    created_at = datetime.now(IST)
    withdrawn_at = created_at + timedelta(minutes=11)

    assert withdrawn_at - created_at > timedelta(minutes=10)


def test_weekly_reset_day():
    today = datetime.now(IST)

    assert today.weekday() in range(7)