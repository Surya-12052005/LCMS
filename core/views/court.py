from core.forms import CourtForm
from core.filters import CourtFilter
from core.models import Court
from django.db.models import Count
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class CourtListView(ListView):
    model = Court
    filterset_class = CourtFilter
    icon = 'bank'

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


class CourtCreateView(CreateView):
    model = Court
    form_class = CourtForm


class CourtUpdateView(UpdateView):
    model = Court
    form_class = CourtForm


class CourtDeleteView(DeleteView):
    model = Court
