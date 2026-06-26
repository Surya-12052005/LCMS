from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import PoliceStationForm
from core.models import PoliceStation


class PoliceStationListView(LoginRequiredMixin, ListView):
    model = PoliceStation
    context_object_name = 'police_stations'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from django.db.models import Count, Q

        stats = self.request.user.police_stations.aggregate(
            total=Count('id', distinct=True),
            active=Count('id', filter=Q(case__status='active'), distinct=True),
        )

        total = stats['total'] or 0
        active = stats['active'] or 0
        inactive = total - active

        if total == 0:
            active_percent = 0.0
            inactive_percent = 0.0
        else:
            active_percent = round((active / total * 100), 1)
            inactive_percent = round((inactive / total * 100), 1)

        context.update(
            {
                'total_police_stations': total,
                'active_police_stations': active,
                'active_police_stations_percent': active_percent,
                'inactive_police_stations': inactive,
                'inactive_police_stations_percent': inactive_percent,
            }
        )
        return context

    def get_queryset(self):
        return self.request.user.police_stations.all()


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
