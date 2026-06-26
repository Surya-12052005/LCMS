from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, UpdateView

from core.forms import PoliceStationForm
from core.models import PoliceStation
from core.views.base import ListView


class PoliceStationListView(ListView):
    model = PoliceStation
    icon = 'building'


class PoliceStationCreateView(LoginRequiredMixin, CreateView):
    model = PoliceStation
    form_class = PoliceStationForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('police_station:list')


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
