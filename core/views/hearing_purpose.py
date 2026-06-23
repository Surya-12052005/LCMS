from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import HearingPurposeForm
from core.models import HearingPurpose


class HearingPurposeListView(LoginRequiredMixin, ListView):
    model = HearingPurpose
    context_object_name = 'hearing_purposes'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_queryset(self):
        return self.request.user.hearing_purposes.all()


class HearingPurposeCreateView(LoginRequiredMixin, CreateView):
    model = HearingPurpose
    form_class = HearingPurposeForm
    success_url = reverse_lazy('hearing_purpose:list')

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
