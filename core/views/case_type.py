from core.forms import CaseTypeForm
from core.filters import CaseTypeFilter
from core.models import CaseType
from django.db.models import Count
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class CaseTypeListView(ListView):
    model = CaseType
    filterset_class = CaseTypeFilter
    icon = 'card-text'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['table'] = {
            'cols': [
                'Name', 
                'Case Count',
                'Status'
            ],
            'fields': [
                'name',
                'case_count', 
                'is_active'
            ]
        }

        return context

    def get_queryset(self):
        qs = super().get_queryset()
        return qs.annotate(case_count=Count("cases"))


class CaseTypeCreateView(CreateView):
    model = CaseType
    form_class = CaseTypeForm


class CaseTypeUpdateView(UpdateView):
    model = CaseType
    form_class = CaseTypeForm


class CaseTypeDeleteView(DeleteView):
    model = CaseType
