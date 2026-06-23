from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import F, Min, OuterRef, Q, Subquery
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import CaseForm
from core.models import Case
from core.utils import DEFAULT_PAGINATE_BY, get_current_date


class CaseListView(LoginRequiredMixin, ListView):
    model = Case
    context_object_name = 'cases'
    paginate_by = DEFAULT_PAGINATE_BY

    def get_queryset(self):
        queryset = (
            self.request.user.cases.all()
            .select_related(
                'court',
                'case_type',
                'client_side',
                'police_station'
            )
            .prefetch_related(
                'clients',
                'advocates'
            )
            .order_by(
                F('next_hearing_date').asc(nulls_last=True),
                '-created_at'
            )
        )

        hearing_date = self.request.GET.get('hearing_date')
        status = self.request.GET.get('status')
        hearing_date__lte = self.request.GET.get('hearing_date__lte')

        if hearing_date__lte:
            queryset = queryset.filter(
                next_hearing_date__lte=hearing_date__lte
            )

        if hearing_date:
            queryset = queryset.filter(
                next_hearing_date=hearing_date
            )

        if status:
            queryset = queryset.filter(
                status=status
            )

        return queryset


class CaseFormMixin:
    form_class = CaseForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs


class CaseCreateView(
    LoginRequiredMixin,
    CaseFormMixin,
    CreateView,
):
    model = Case
    success_url = reverse_lazy('case:list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class CaseUpdateView(
    LoginRequiredMixin,
    CaseFormMixin,
    UpdateView,
):
    model = Case
    success_url = reverse_lazy('case:list')

    def get_queryset(self):
        return self.request.user.cases.all()


class CaseDeleteView(LoginRequiredMixin, DeleteView):
    model = Case
    success_url = reverse_lazy('case:list')

    def get_queryset(self):
        return self.request.user.cases.all()
