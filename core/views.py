from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render

from core.forms import CustomAuthenticationForm


def index(request):
    return render(request, 'core/index.html')


class CustomLoginView(LoginView):
    authentication_form = CustomAuthenticationForm
    template_name = 'core/login.html'
    redirect_authenticated_user = True


class CustomLogoutView(LogoutView):
    pass
