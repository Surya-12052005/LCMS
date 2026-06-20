from core.utils import DEFAULT_PAGINATE_BY
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import CaseForm
from core.models import Case

from django.db.models import Min, Q, F
from core.utils import get_current_date

class CaseListView(LoginRequiredMixin, ListView):
    model = Case
    context_object_name = 'cases'
    paginate_by = DEFAULT_PAGINATE_BY

    def get_queryset(self):
        today = get_current_date()
        queryset = (
            self.request.user.cases.all()
            .select_related('court', 'case_type', 'client_side')
            .prefetch_related('clients', 'advocates')
            .annotate(
                upcoming_hearing=Min(
                    'hearings__next_date',
                    filter=Q(hearings__next_date__gte=today)
                )
            )
            .order_by(F('upcoming_hearing').asc(nulls_last=True), '-created_at')
        )
        hearing_date = self.request.GET.get('hearing_date')
        status = self.request.GET.get('status')

        if hearing_date:
            queryset = queryset.filter(hearings__next_date=hearing_date).distinct()
        if status:
            queryset = queryset.filter(status=status).distinct()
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
