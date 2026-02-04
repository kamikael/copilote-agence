from app.utils.time import utc_now
from datetime import datetime, timezone

def utc_now():
    """Return current UTC datetime with timezone info"""
    return datetime.now(timezone.utc)
