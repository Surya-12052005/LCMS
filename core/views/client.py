from core.forms import ClientForm
from core.filters import ClientFilter
from core.models import Client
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
                'Status'
            ],
            'fields': [
                'name',
                'phone',
                'email',
                'address',
                'referred_person', 
                'is_active'
            ]
        }

        return context


class ClientCreateView(CreateView):
    model = Client
    form_class = ClientForm


class ClientUpdateView(UpdateView):
    model = Client
    form_class = ClientForm


class ClientDeleteView(DeleteView):
    model = Client
