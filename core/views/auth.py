from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView

from core.forms import LogInForm, SignUpForm


def index(request):
    if request.user.is_authenticated:
        from datetime import timedelta

        from django.db.models import Count, Q

        from core.utils import get_current_date

        today = get_current_date()
        tomorrow = today + timedelta(days=1)

        # court_wise_counts = (
        #     request.user.cases
        #     .values('court__name')
        #     .annotate(case_count=Count('id'))
        #     .order_by('court__name')
        # )

        court_wise_counts = (
            request.user.courts
            .filter(is_active=True)
            .annotate(
                case_count=Count(
                    "cases",
                    filter=Q(cases__user=request.user),
                )
            )
            .order_by("name")
        )

        case_type_wise_counts = (
            request.user.case_types
            .filter(is_active=True)
            .annotate(
                case_count=Count(
                    "cases",
                    filter=Q(cases__user=request.user),
                )
            )
            .order_by("name")
        )

        case_stats = request.user.cases.aggregate(
            total=Count('id', distinct=True),
            active=Count('id', filter=Q(status='active'), distinct=True),
            decided=Count('id', filter=Q(status='decided'), distinct=True),
            awaited=Count(
                'id',
                filter=Q(status='active')
                & (Q(next_hearing_date__isnull=True) | Q(next_hearing_date__lt=today)),
                distinct=True,
            ),
            today=Count('id', filter=Q(next_hearing_date=today), distinct=True),
            tomorrow=Count('id', filter=Q(next_hearing_date=tomorrow), distinct=True),
        )

        total_cases = case_stats['total'] or 0
        active_cases = case_stats['active'] or 0
        decided_cases = case_stats['decided'] or 0
        awaited_cases = case_stats['awaited'] or 0

        context = {
            'total_cases': total_cases,
            'active_cases': active_cases,
            'decided_cases': decided_cases,
            'awaited_cases': awaited_cases,
            'today_count': case_stats['today'] or 0,
            'tomorrow_count': case_stats['tomorrow'] or 0,
            'today_date': today.strftime('%Y-%m-%d'),
            'tomorrow_date': tomorrow.strftime('%Y-%m-%d'),
            'court_wise_counts': court_wise_counts,
            'case_type_wise_counts': case_type_wise_counts,
        }

        return render(request, 'core/dashboard.html', context)

    return render(request, 'core/index.html')


class CustomLoginView(LoginView):
    authentication_form = LogInForm
    template_name = 'core/login.html'
    redirect_authenticated_user = True


class CustomLogoutView(LogoutView):
    pass


class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = 'core/signup.html'
    success_url = reverse_lazy('index')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('index')
        return super().dispatch(request, *args, **kwargs)


def calendar(request):
    from core.utils import get_current_date

    today = get_current_date()
    context = {'today': today}
    return render(request, 'core/calendar.html', context)


def configuration(request):
    if request.user.is_authenticated:
        return render(request, 'core/configurations.html')

    return redirect('login')
