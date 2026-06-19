from datetime import timedelta

from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView

from core.forms import LogInForm, SignUpForm
from core.utils import get_current_date


def index(request):
    if request.user.is_authenticated:
        today = get_current_date()
        tomorrow = today + timedelta(days=1)

        # SELECT core_case.case_number, core_hearing.next_date FROM core_hearing
        # JOIN core_case ON core_hearing.case_id = core_case.id
        # WHERE core_hearing.next_date = '';

        today_count = (
            request.user.cases.filter(hearings__next_date=today).distinct().count()
        )
        tomorrow_count = (
            request.user.cases.filter(hearings__next_date=tomorrow).distinct().count()
        )

        total_cases = request.user.cases.all().count()
        active_cases = request.user.cases.filter(status='active').count()
        decided_cases = request.user.cases.filter(status='decided').count()

        context = {
            'total_cases': total_cases,
            'active_cases': active_cases,
            'decided_cases': decided_cases,
            'today_count': today_count,
            'tomorrow_count': tomorrow_count,
            'today_date': today.strftime('%Y-%m-%d'),
            'tomorrow_date': tomorrow.strftime('%Y-%m-%d'),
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


def payments(request):
    return render(request, 'core/payments.html')


def calendar(request):
    return render(request, 'core/calendar.html')
