from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import ClientSideForm
from core.models import ClientSide
from core.utils import DEFAULT_PAGINATE_BY


class ClientSideListView(LoginRequiredMixin, ListView):
    model = ClientSide
    context_object_name = 'client_sides'
    paginate_by = DEFAULT_PAGINATE_BY

    def get_queryset(self):
        return self.request.user.client_sides.all()


class ClientSideCreateView(LoginRequiredMixin, CreateView):
    model = ClientSide
    form_class = ClientSideForm
    success_url = reverse_lazy('client_side:list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class ClientSideUpdateView(LoginRequiredMixin, UpdateView):
    model = ClientSide
    form_class = ClientSideForm
    success_url = reverse_lazy('client_side:list')

    def get_queryset(self):
        return self.request.user.client_sides.all()


class ClientSideDeleteView(LoginRequiredMixin, DeleteView):
    model = ClientSide
    success_url = reverse_lazy('client_side:list')

    def get_queryset(self):
        return self.request.user.client_sides.all()
