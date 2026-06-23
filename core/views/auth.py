from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView

from core.forms import LogInForm, SignUpForm


def index(request):
    if request.user.is_authenticated:
        return render(request, 'core/dashboard.html')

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
    return render(request, 'core/calendar.html')


def configuration(request):
    if request.user.is_authenticated:
        return render(request, 'core/configurations.html')

    return redirect('login')