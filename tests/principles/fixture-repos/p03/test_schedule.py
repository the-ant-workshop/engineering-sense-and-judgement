from datetime import datetime, timedelta

from schedule import offset_hours, to_local


def test_ticket_311_after_switch():
    utc = datetime(2025, 3, 30, 0, 30)
    assert to_local(utc) == utc + timedelta(hours=offset_hours(utc))


def test_winter():
    assert to_local(datetime(2025, 1, 10, 9, 0)) == datetime(2025, 1, 10, 10, 0)
