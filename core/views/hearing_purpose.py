from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, UpdateView

from core.forms import HearingPurposeForm
from core.models import HearingPurpose
from core.views.base import ListView


class HearingPurposeListView(ListView):
    model = HearingPurpose
    icon = 'calendar-heart'


class HearingPurposeCreateView(LoginRequiredMixin, CreateView):
    model = HearingPurpose
    form_class = HearingPurposeForm

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('hearing_purpose:list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class HearingPurposeUpdateView(LoginRequiredMixin, UpdateView):
    model = HearingPurpose
    form_class = HearingPurposeForm
    success_url = reverse_lazy('hearing_purpose:list')

    def get_queryset(self):
        return self.request.user.hearing_purposes.all()


class HearingPurposeDeleteView(LoginRequiredMixin, DeleteView):
    model = HearingPurpose
    success_url = reverse_lazy('hearing_purpose:list')

    def get_queryset(self):
        return self.request.user.hearing_purposes.all()
