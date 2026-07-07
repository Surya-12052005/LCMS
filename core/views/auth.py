from datetime import timedelta

from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Count, Q
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.urls import reverse

from core.forms import LogInForm, SignUpForm
from core.models import Case, CaseType, Court
from core.utils import get_current_date

from django.http import JsonResponse
from django.utils.dateparse import parse_datetime
from django.contrib.auth.decorators import login_required


def index(request):
    if not request.user.is_authenticated:
        return render(request, 'core/index.html')

    today = get_current_date()
    tomorrow = today + timedelta(days=1)

    user = request.user
    cases = user.cases

    court_wise_counts = (
        Court.objects.filter(user=user, is_active=True)
        .annotate(
            case_count=Count(
                'cases',
                filter=Q(cases__status='active')
            )
        )
        .order_by('name')
    )

    case_type_wise_counts = (
        CaseType.objects.filter(user=user, is_active=True)
        .annotate(
            case_count=Count(
                'cases',
                filter=Q(cases__status='active')
            )
        )
        .order_by('name')
    )

    case_stats = cases.aggregate(
        total=Count('id'),
        active=Count('id', filter=Q(status='active')),
        decided=Count('id', filter=Q(status='decided')),
        abandoned=Count('id', filter=Q(status='abandoned')),
        awaited=Count(
            'id',
            filter=Q(status='active')
            & (Q(next_hearing_date__isnull=True) | Q(next_hearing_date__lt=today)),
        ),
        today=Count('id', filter=Q(next_hearing_date=today)),
        tomorrow=Count('id', filter=Q(next_hearing_date=tomorrow)),
    )

    context = {
        **case_stats,
        'today_date': today.strftime('%Y-%m-%d'),
        'tomorrow_date': tomorrow.strftime('%Y-%m-%d'),
        'court_wise_counts': court_wise_counts,
        'case_type_wise_counts': case_type_wise_counts,
    }

    return render(request, 'core/dashboard.html', context)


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


@login_required
def calendar_events(request):
    start = request.GET.get("start")
    end = request.GET.get("end")

    if start:
        start = parse_datetime(start) or parse_datetime(start + "T00:00:00")
    if end:
        end = parse_datetime(end) or parse_datetime(end + "T00:00:00")

    cases = (
        Case.objects
        .filter(
            user=request.user,
            next_hearing_date__isnull=False,
        )
        .values("id", "case_number", "file_name", "next_hearing_date")
    )

    if start and end:
        cases = cases.filter(
            next_hearing_date__gte=start.date(),
            next_hearing_date__lt=end.date()
        )

    events = [
        {
            "title": f'{case["case_number"]} | {case["file_name"]}',
            "start": case["next_hearing_date"].isoformat(),
            "url": reverse("case:update", kwargs={"pk": case["id"]}),
        }
        for case in cases
    ]

    return JsonResponse(events, safe=False)


def calendar(request):
    from core.utils import get_current_date

    today = get_current_date()
    context = {'today': today}
    return render(request, 'core/calendar.html', context)


def configuration(request):
    if request.user.is_authenticated:
        return render(request, 'core/configurations.html')

    return redirect('login')
