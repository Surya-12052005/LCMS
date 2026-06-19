from django.utils import timezone

def get_current_date():
    """
    Returns the current date in the current/default local time zone.
    Uses Django's timezone.localdate() to ensure the date is translated from UTC 
    to the configured TIME_ZONE (e.g. Asia/Kolkata).
    """
    return timezone.localdate()
