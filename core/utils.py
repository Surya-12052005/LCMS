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
        today = get_current_date()
        tomorrow = today + timedelta(days=1)
        now = timezone.now()

        # Global case stats
        total_cases = request.user.cases.count()
        active_cases = request.user.cases.filter(status='active').count()
        decided_cases = request.user.cases.filter(status='decided').count()
        awaited_cases = request.user.cases.filter(
            status='active',
            next_hearing_date__isnull=True
        ).count()

        if total_cases == 0:
            case_active_percent = 0
            case_decided_percent = 0
            case_awaited_percent = 0
        else:
            case_active_percent = round((active_cases / total_cases * 100), 1)
            case_decided_percent = round((decided_cases / total_cases * 100), 1)
            case_awaited_percent = round((awaited_cases / total_cases * 100), 1)

        # Global Hearing stats
        today_count = request.user.cases.filter(
            next_hearing_date=today
        ).count()
        tomorrow_count = request.user.cases.filter(
            next_hearing_date=tomorrow
        ).count()

        # Global Court stats
        total_courts = request.user.courts.count()
        active_courts = request.user.courts.filter(cases__status='active').distinct().count()
        inactive_courts = total_courts - active_courts

        if total_courts == 0:
            court_active_percent = 0
            court_inactive_percent = 0
        else:
            court_active_percent = round((active_courts / total_courts * 100), 1)
            court_inactive_percent = round((inactive_courts / total_courts * 100), 1)


        # Global client stats
        total_clients = request.user.clients.count()
        active_clients = request.user.clients.filter(cases__status='active').distinct().count()

        if total_clients == 0:
            client_active_percent = 0
        else:
            client_active_percent = round((active_clients / total_clients * 100), 1)

        new_clients_count = request.user.clients.filter(
            created_at__year=now.year, created_at__month=now.month
        ).count()

        # referred_clients = (
        #     request.user.clients.exclude(referred_person='')
        #     .exclude(referred_person__isnull=True)
        #     .count()
        # )

        # Global advocates stats
        total_advocates = request.user.advocates.count()
        active_advocates = request.user.advocates.filter(cases__status='active').distinct().count()

        if total_advocates == 0:
            advocate_active_percent = 0
        else:
            advocate_active_percent = round((active_advocates / total_advocates * 100), 1)

        new_advocates_count = request.user.advocates.filter(
            created_at__year=now.year, created_at__month=now.month
        ).count()
        
        # Global payment stats
        from django.db.models import Sum

        user_payments = request.user.payments.all()
        month_payments = user_payments.filter(
            payment_date__year=now.year, payment_date__month=now.month
        )

        total_payments = user_payments.count()
        payments_total_amount = (
            user_payments.aggregate(total=Sum('amount'))['total'] or 0
        )
        payments_month_amount = (
            month_payments.aggregate(total=Sum('amount'))['total'] or 0
        )
        payments_month_count = month_payments.count()

        # Global expense stats
        user_expenses = request.user.expenses.all()
        month_expenses = user_expenses.filter(
            expense_date__year=now.year, expense_date__month=now.month
        )

        total_expenses = user_expenses.count()
        expenses_total_amount = (
            user_expenses.aggregate(total=Sum('amount'))['total'] or 0
        )
        expenses_month_amount = (
            month_expenses.aggregate(total=Sum('amount'))['total'] or 0
        )
        expenses_month_count = month_expenses.count()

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
