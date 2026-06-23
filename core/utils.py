from datetime import timedelta

from django.utils import timezone

DEFAULT_PAGINATE_BY = 10


def get_current_date():
    """
    Returns the current date in the current/default local time zone.
    Uses Django's timezone.localdate() to ensure the date is translated from UTC
    to the configured TIME_ZONE (e.g. Asia/Kolkata).
    """
    return timezone.localdate()


def get_annotated_clients(queryset):
    """
    Annotates a client queryset with total_cases and active_cases_count.
    Useful globally to avoid N+1 queries when accessing these stats per client.
    """
    from django.db.models import Count, Q

    return queryset.annotate(
        total_cases=Count('cases', distinct=True),
        active_cases_count=Count(
            'cases', filter=Q(cases__status='active'), distinct=True
        ),
    )


def get_annotated_advocates(queryset):
    """
    Annotates an advocate queryset with total_cases and active_cases_count.
    Useful globally to avoid N+1 queries when accessing these stats per advocate.
    """
    from django.db.models import Count, Q

    return queryset.annotate(
        total_cases=Count('cases', distinct=True),
        active_cases_count=Count(
            'cases', filter=Q(cases__status='active'), distinct=True
        ),
    )
