from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import CaseForm, CourtForm, LogInForm, SignUpForm
from core.models import (
    Case,
    Client,
    Advocate,
    Court,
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


class UserCaseFormMixin:
    form_class = CaseForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs


class UserCaseCreateView(
    LoginRequiredMixin,
    UserCaseFormMixin,
    CreateView,
):
    model = Case
    template_name = 'core/case_create.html'
    success_url = reverse_lazy('case-list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class UserCaseUpdateView(
    LoginRequiredMixin,
    UserCaseFormMixin,
    UpdateView,
):
    model = Case
    template_name = 'core/case_update.html'
    success_url = reverse_lazy('case-list')

    def get_queryset(self):
        return self.request.user.cases.all()


class UserCaseDeleteView(LoginRequiredMixin, DeleteView):
    model = Case
    template_name = 'core/case_delete.html'
    success_url = reverse_lazy('case-list')

    def get_queryset(self):
        return self.request.user.cases.all()


class UserClientListView(LoginRequiredMixin, ListView):
    model = Client
    template_name = 'core/clients.html'
    context_object_name = 'clients'

    def get_queryset(self):
        return self.request.user.clients.all()
    
    class UserAdvocateListView(LoginRequiredMixin, ListView):
        model = Advocate
        template_name = 'core/advocate.html'
        context_object_name = 'advocates'

        def get_queryset(self):
            return self.request.user.advocates.all()


class UserClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    template_name = 'core/client_create.html'
    fields = ['name', 'phone', 'email', 'address', 'referred_person']
    success_url = reverse_lazy('client-list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class UserClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Client
    template_name = 'core/client_update.html'
    fields = ['name', 'phone', 'email', 'address', 'referred_person']
    success_url = reverse_lazy('client-list')

    def get_queryset(self):
        return self.request.user.clients.all()


class UserClientDeleteView(LoginRequiredMixin, DeleteView):
    model = Client
    template_name = 'core/client_delete.html'
    success_url = reverse_lazy('client-list')

    def get_queryset(self):
        return self.request.user.clients.all()


class CourtListView(LoginRequiredMixin, ListView):
    model = Court
    template_name = 'core/courts.html'
    context_object_name = 'courts'

    def get_queryset(self):
        return self.request.user.courts.all()


class CourtCreateView(LoginRequiredMixin, CreateView):
    model = Court
    form_class = CourtForm
    success_url = reverse_lazy('court-list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class CourtUpdateView(LoginRequiredMixin, UpdateView):
    model = Court
    form_class = CourtForm
    success_url = reverse_lazy('court-list')


class CourtDeleteView(LoginRequiredMixin, DeleteView):
    model = Court
    success_url = reverse_lazy('court-list')


class AdvocateListView(LoginRequiredMixin, ListView):
    model = Advocate
    context_object_name = 'advocates'

    def get_queryset(self):
        return self.request.user.advocates.all()


def payments(request):
    return render(request, 'core/payments.html')


def calendar(request):
    return render(request, 'core/calendar.html')