from datetime import timedelta
from django.utils import timezone

DEFAULT_PAGINATE_BY = 15

def get_current_date():
    """
    Returns the current date in the current/default local time zone.
    Uses Django's timezone.localdate() to ensure the date is translated from UTC
    to the configured TIME_ZONE (e.g. Asia/Kolkata).
    """
    return timezone.localdate()


def dashboard_stats(request):
    """
    Provides global context variables for case statistics and date information.
    These variables will be available on all templates if the user is authenticated.
    """
    if request.user.is_authenticated:
        today = get_current_date()
        tomorrow = today + timedelta(days=1)

        total_cases = request.user.cases.count()
        active_cases = request.user.cases.filter(status='active').count()
        decided_cases = request.user.cases.filter(status='decided').count()

        today_count = (
            request.user.cases.filter(hearings__next_date=today).distinct().count()
        )
        tomorrow_count = (
            request.user.cases.filter(hearings__next_date=tomorrow).distinct().count()
        )

        if total_cases == 0:
            active_percent = 0
            decided_percent = 0
        else:
            active_percent = round((active_cases / total_cases * 100), 1)
            decided_percent = round((decided_cases / total_cases * 100), 1)

        return {
            'total_cases': total_cases,
            'active_cases': active_cases,
            'active_percent': active_percent,
            'decided_cases': decided_cases,
            'decided_percent': decided_percent,
            'today_count': today_count,
            'tomorrow_count': tomorrow_count,
            'today_date': today.strftime('%Y-%m-%d'),
            'tomorrow_date': tomorrow.strftime('%Y-%m-%d'),
        }
    return {}
