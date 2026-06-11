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


class UserCaseCreateView(LoginRequiredMixin, CreateView):
    model = Case
    template_name = 'core/case_create.html'
    fields = [
        'client',
        'court',
        'advocate',
        'cnr_number',
        'case_number',
        'file_name',
        'case_type',
        'client_side',
        'filing_date',
        'status',
        'under_section',
        'police_station',
        'fir_number',
        'notes',
        'opposing_party_name',
        'opposing_counsel_name',
        'opposing_counsel_phone',
        'billing_type',
        'fixed_amount',
        'per_hearing_amount',
    ]
    success_url = reverse_lazy('cases')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        user = self.request.user
        # Restrict FK dropdowns to current user's own objects
        form.fields['client'].queryset = Client.objects.filter(user=user)
        form.fields['court'].queryset = Court.objects.filter(user=user)
        form.fields['advocate'].queryset = Advocate.objects.filter(user=user)
        form.fields['case_type'].queryset = CaseType.objects.filter(user=user)
        form.fields['client_side'].queryset = ClientSide.objects.filter(user=user)
        form.fields['police_station'].queryset = PoliceStation.objects.filter(user=user)
        return form

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
