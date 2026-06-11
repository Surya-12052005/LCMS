from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import LogInForm, SignUpForm
from core.models import (
    Advocate,
    Case,
    CaseType,
    Client,
    ClientSide,
    Court,
    PoliceStation,
)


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


class UserCaseListView(LoginRequiredMixin, ListView):
    model = Case
    template_name = 'core/cases.html'
    context_object_name = 'cases'

    def get_queryset(self):
        return self.request.user.cases.all()


class UserClientDeleteView(LoginRequiredMixin, DeleteView):
    model = Client
    template_name = 'core/client_delete.html'
    success_url = reverse_lazy('clients')

class UserClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Client
    template_name = 'core/client_update.html'
    fields = ['name', 'phone', 'email', 'address', 'referred_person']
    success_url = reverse_lazy('clients')

class UserClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    template_name = 'core/client_create.html'
    fields = ['name', 'phone', 'email', 'address', 'referred_person']
    success_url = reverse_lazy('clients')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class UserClientListView(LoginRequiredMixin, ListView):
    model = Client
    template_name = 'core/clients.html'
    context_object_name = 'clients'

    def get_queryset(self):
        return self.request.user.clients.all()
