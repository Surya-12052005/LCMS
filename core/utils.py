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


def dashboard_stats(request):
    """
    Provides global context variables for case statistics and date information.
    These variables will be available on all templates if the user is authenticated.
    """
    if request.user.is_authenticated:
        from django.db.models import Count, Q, Sum
        today = get_current_date()
        tomorrow = today + timedelta(days=1)
        now = timezone.now()

        # Global Case Stats (1 query)
        case_stats = request.user.cases.aggregate(
            total=Count('id', distinct=True),
            active=Count('id', filter=Q(status='active'), distinct=True),
            decided=Count('id', filter=Q(status='decided'), distinct=True),
            awaited=Count('id', filter=Q(status='active', next_hearing_date__isnull=True), distinct=True),
            today=Count('id', filter=Q(next_hearing_date=today), distinct=True),
            tomorrow=Count('id', filter=Q(next_hearing_date=tomorrow), distinct=True)
        )
        
        total_cases = case_stats['total'] or 0
        active_cases = case_stats['active'] or 0
        decided_cases = case_stats['decided'] or 0
        awaited_cases = case_stats['awaited'] or 0
        today_count = case_stats['today'] or 0
        tomorrow_count = case_stats['tomorrow'] or 0

        if total_cases == 0:
            case_active_percent = 0
            case_decided_percent = 0
            case_awaited_percent = 0
        else:
            case_active_percent = round((active_cases / total_cases * 100), 1)
            case_decided_percent = round((decided_cases / total_cases * 100), 1)
            case_awaited_percent = round((awaited_cases / total_cases * 100), 1)

        # Global Court Stats (1 query)
        court_stats = request.user.courts.aggregate(
            total=Count('id', distinct=True),
            active=Count('id', filter=Q(cases__status='active'), distinct=True)
        )
        total_courts = court_stats['total'] or 0
        active_courts = court_stats['active'] or 0
        inactive_courts = total_courts - active_courts

        if total_courts == 0:
            court_active_percent = 0
            court_inactive_percent = 0
        else:
            court_active_percent = round((active_courts / total_courts * 100), 1)
            court_inactive_percent = round((inactive_courts / total_courts * 100), 1)

        # Global Client Stats (1 query)
        client_stats = request.user.clients.aggregate(
            total=Count('id', distinct=True),
            active=Count('id', filter=Q(cases__status='active'), distinct=True),
            new=Count('id', filter=Q(created_at__year=now.year, created_at__month=now.month), distinct=True)
        )
        total_clients = client_stats['total'] or 0
        active_clients = client_stats['active'] or 0
        new_clients_count = client_stats['new'] or 0

        if total_clients == 0:
            client_active_percent = 0
        else:
            client_active_percent = round((active_clients / total_clients * 100), 1)

        # Global Advocate Stats (1 query)
        advocate_stats = request.user.advocates.aggregate(
            total=Count('id', distinct=True),
            active=Count('id', filter=Q(cases__status='active'), distinct=True),
            new=Count('id', filter=Q(created_at__year=now.year, created_at__month=now.month), distinct=True)
        )
        total_advocates = advocate_stats['total'] or 0
        active_advocates = advocate_stats['active'] or 0
        new_advocates_count = advocate_stats['new'] or 0

        if total_advocates == 0:
            advocate_active_percent = 0
        else:
            advocate_active_percent = round((active_advocates / total_advocates * 100), 1)

        # Global Payment Stats (1 query)
        payment_stats = request.user.payments.aggregate(
            total_count=Count('id', distinct=True),
            total_amount=Sum('amount'),
            month_count=Count('id', filter=Q(payment_date__year=now.year, payment_date__month=now.month), distinct=True),
            month_amount=Sum('amount', filter=Q(payment_date__year=now.year, payment_date__month=now.month))
        )
        total_payments = payment_stats['total_count'] or 0
        payments_total_amount = payment_stats['total_amount'] or 0
        payments_month_count = payment_stats['month_count'] or 0
        payments_month_amount = payment_stats['month_amount'] or 0

        # Global Expense Stats (1 query)
        expense_stats = request.user.expenses.aggregate(
            total_count=Count('id', distinct=True),
            total_amount=Sum('amount'),
            month_count=Count('id', filter=Q(expense_date__year=now.year, expense_date__month=now.month), distinct=True),
            month_amount=Sum('amount', filter=Q(expense_date__year=now.year, expense_date__month=now.month))
        )
        total_expenses = expense_stats['total_count'] or 0
        expenses_total_amount = expense_stats['total_amount'] or 0
        expenses_month_count = expense_stats['month_count'] or 0
        expenses_month_amount = expense_stats['month_amount'] or 0

        return {
            'total_cases': total_cases,
            'active_cases': active_cases,
            'case_active_percent': case_active_percent,
            'decided_cases': decided_cases,
            'awaited_cases': awaited_cases,
            'case_decided_percent': case_decided_percent,
            'case_awaited_percent': case_awaited_percent,

            'today_count': today_count,
            'tomorrow_count': tomorrow_count,
            'today_date': today.strftime('%Y-%m-%d'),
            'tomorrow_date': tomorrow.strftime('%Y-%m-%d'),

            'total_clients': total_clients,
            'active_clients': active_clients,
            'client_active_percent': client_active_percent,
            # 'referred_clients': referred_clients,
            'new_clients_count': new_clients_count,

            'total_payments': total_payments,
            'payments_total_amount': payments_total_amount,
            'payments_month_amount': payments_month_amount,
            'payments_month_count': payments_month_count,

            'total_expenses': total_expenses,
            'expenses_total_amount': expenses_total_amount,
            'expenses_month_amount': expenses_month_amount,
            'expenses_month_count': expenses_month_count,

            'total_courts': total_courts,
            'active_courts': active_courts,
            'inactive_courts': inactive_courts,
            'court_active_percent': court_active_percent,
            'court_inactive_percent': court_inactive_percent,

            'total_advocates': total_advocates,
            'active_advocates': active_advocates,
            'advocate_active_percent': advocate_active_percent,
            'new_advocates_count': new_advocates_count,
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
