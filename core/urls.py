from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from . import views
from .forms import CustomAuthenticationForm

urlpatterns = [
    path('', views.index, name='index'),
    path(
        'login/',
        LoginView.as_view(
            authentication_form=CustomAuthenticationForm,
            template_name='core/login.html',
        ),
        name='login',
    ),
    path('logout/', LogoutView.as_view(), name='logout'),
]
