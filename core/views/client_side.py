from core.forms import ClientSideForm
from core.filters import ClientSideFilter
from core.models import ClientSide
from django.db.models import Count
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class ClientSideListView(ListView):
    model = ClientSide
    filterset_class = ClientSideFilter
    icon = 'person-vcard'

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



class ClientSideCreateView(CreateView):
    model = ClientSide
    form_class = ClientSideForm


class ClientSideUpdateView(UpdateView):
    model = ClientSide
    form_class = ClientSideForm


class ClientSideDeleteView(DeleteView):
    model = ClientSide
