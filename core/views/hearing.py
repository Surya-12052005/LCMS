from core.utils import DEFAULT_PAGINATE_BY
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import HearingForm
from core.models import Hearing


class HearingListView(LoginRequiredMixin, ListView):
    model = Hearing
    context_object_name = 'hearings'
    paginate_by = DEFAULT_PAGINATE_BY

    def get_queryset(self):
        return self.request.user.hearings.all()


class HearingCreateView(LoginRequiredMixin, CreateView):
    model = Hearing
    form_class = HearingForm
    success_url = reverse_lazy('hearing:list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class HearingUpdateView(LoginRequiredMixin, UpdateView):
    model = Hearing
    form_class = HearingForm
    success_url = reverse_lazy('hearing:list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def get_queryset(self):
        return self.request.user.hearings.all()


class HearingDeleteView(LoginRequiredMixin, DeleteView):
    model = Hearing
    success_url = reverse_lazy('hearing:list')

    def get_queryset(self):
        return self.request.user.hearings.all()
