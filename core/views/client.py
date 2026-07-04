from core.forms import ClientForm
from core.filters import ClientFilter
from core.models import Client
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class ClientListView(ListView):
    model = Client
    filterset_class = ClientFilter
    icon = 'file-person'


class ClientCreateView(CreateView):
    model = Client
    form_class = ClientForm


class ClientUpdateView(UpdateView):
    model = Client
    form_class = ClientForm


class ClientDeleteView(DeleteView):
    model = Client
