from core.forms import ClientSideForm
from core.filters import ClientSideFilter
from core.models import ClientSide
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class ClientSideListView(ListView):
    model = ClientSide
    filterset_class = ClientSideFilter
    icon = 'person-vcard'


class ClientSideCreateView(CreateView):
    model = ClientSide
    form_class = ClientSideForm


class ClientSideUpdateView(UpdateView):
    model = ClientSide
    form_class = ClientSideForm


class ClientSideDeleteView(DeleteView):
    model = ClientSide
