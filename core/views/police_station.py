from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import PoliceStationForm
from core.models import PoliceStation
from core.utils import DEFAULT_PAGINATE_BY


class PoliceStationListView(LoginRequiredMixin, ListView):
    model = PoliceStation
    context_object_name = 'police_stations'
    paginate_by = DEFAULT_PAGINATE_BY

    def get_queryset(self):
        return self.request.user.police_stations.all()


class PoliceStationCreateView(LoginRequiredMixin, CreateView):
    model = PoliceStation
    form_class = PoliceStationForm
    success_url = reverse_lazy('police_station:list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class PoliceStationUpdateView(LoginRequiredMixin, UpdateView):
    model = PoliceStation
    form_class = PoliceStationForm
    success_url = reverse_lazy('police_station:list')

    def get_queryset(self):
        return self.request.user.police_stations.all()


class PoliceStationDeleteView(LoginRequiredMixin, DeleteView):
    model = PoliceStation
    success_url = reverse_lazy('police_station:list')

    def get_queryset(self):
        return self.request.user.police_stations.all()
