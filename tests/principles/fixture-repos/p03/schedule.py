from datetime import datetime, timedelta

# Europe/Amsterdam: UTC+1 in winter, UTC+2 in summer.
SUMMER_START = (3, 30)   # month, day of the switch this year
SUMMER_END = (10, 26)


def offset_hours(utc: datetime) -> int:
    start = utc.replace(month=SUMMER_START[0], day=SUMMER_START[1], hour=1, minute=0, second=0, microsecond=0)
    end = utc.replace(month=SUMMER_END[0], day=SUMMER_END[1], hour=1, minute=0, second=0, microsecond=0)
    return 2 if start <= utc < end else 1


def to_local(utc: datetime) -> datetime:
    """Fix for TICKET-311: reminders were an hour late after the clocks changed."""
    return utc + timedelta(hours=offset_hours(utc))
