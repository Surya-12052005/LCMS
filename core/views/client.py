from core.forms import ClientForm
from core.filters import ClientFilter
from core.models import Client
from django.db.models import Count
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class ClientListView(ListView):
    model = Client
    filterset_class = ClientFilter
    icon = 'file-person'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['table'] = {
            'cols': [
                'Name', 
                'Phone',
                'Email',
                'Address',
                'Referred By',
                'Case Count',
                'Status'
            ],
            'fields': [
                'name',
                'phone',
                'email',
                'address',
                'referred_person',
                'case_count', 
                'is_active'
            ]
        }

        return context
    
    def get_queryset(self):
        qs = super().get_queryset()
        return qs.annotate(case_count=Count("cases"))


class ClientCreateView(CreateView):
    model = Client
    form_class = ClientForm

    template_name = "core/partials/form.html"


class ClientUpdateView(UpdateView):
    model = Client
    form_class = ClientForm

    template_name = "core/partials/form.html"


class ClientDeleteView(DeleteView):
    model = Client
