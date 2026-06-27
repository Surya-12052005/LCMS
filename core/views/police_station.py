from core.forms import PoliceStationForm
from core.models import PoliceStation
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class PoliceStationListView(ListView):
    model = PoliceStation
    icon = 'building'


class PoliceStationCreateView(CreateView):
    model = PoliceStation
    form_class = PoliceStationForm


class PoliceStationUpdateView(UpdateView):
    model = PoliceStation
    form_class = PoliceStationForm


class PoliceStationDeleteView(DeleteView):
    model = PoliceStation
