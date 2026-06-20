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
            case_active_percent = 0
            case_decided_percent = 0
        else:
            case_active_percent = round((active_cases / total_cases * 100), 1)
            case_decided_percent = round((decided_cases / total_cases * 100), 1)

        # Global client stats
        total_clients = request.user.clients.count()
        active_clients = request.user.clients.filter(cases__status='active').distinct().count()
        client_active_percent = int((active_clients / total_clients) * 100) if total_clients > 0 else 0

        # Global payment stats
        from django.db.models import Sum
        now = timezone.now()
        user_payments = request.user.payments.all()
        month_payments = user_payments.filter(payment_date__year=now.year, payment_date__month=now.month)
        
        total_payments = user_payments.count()
        total_amount = user_payments.aggregate(total=Sum('amount'))['total'] or 0
        month_amount = month_payments.aggregate(total=Sum('amount'))['total'] or 0
        month_count = month_payments.count()

        return {
            'total_cases': total_cases,
            'active_cases': active_cases,
            'case_active_percent': case_active_percent,
            'decided_cases': decided_cases,
            'case_decided_percent': case_decided_percent,
            'today_count': today_count,
            'tomorrow_count': tomorrow_count,
            'today_date': today.strftime('%Y-%m-%d'),
            'tomorrow_date': tomorrow.strftime('%Y-%m-%d'),
            'total_clients': total_clients,
            'active_clients': active_clients,
            'client_active_percent': client_active_percent,
            'total_payments': total_payments,
            'total_amount': total_amount,
            'month_amount': month_amount,
            'month_count': month_count,
        }
    return {}


def get_annotated_clients(queryset):
    """
    Annotates a client queryset with total_cases and active_cases_count.
    Useful globally to avoid N+1 queries when accessing these stats per client.
    """
    from django.db.models import Count, Q
    return queryset.annotate(
        total_cases=Count('cases', distinct=True),
        active_cases_count=Count('cases', filter=Q(cases__status='active'), distinct=True)
    )
