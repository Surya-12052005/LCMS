from core.forms import PoliceStationForm
from core.filters import PoliceStationFilter
from core.models import PoliceStation
from django.db.models import Count
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class PoliceStationListView(ListView):
    model = PoliceStation
    filterset_class = PoliceStationFilter
    icon = 'building'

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


class PoliceStationCreateView(CreateView):
    model = PoliceStation
    form_class = PoliceStationForm


class PoliceStationUpdateView(UpdateView):
    model = PoliceStation
    form_class = PoliceStationForm


class PoliceStationDeleteView(DeleteView):
    model = PoliceStation
