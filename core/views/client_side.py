from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, UpdateView

from core.forms import ClientSideForm
from core.models import ClientSide
from core.views.base import ListView


class ClientSideListView(ListView):
    model = ClientSide
    icon = 'person-vcard'


class ClientSideCreateView(LoginRequiredMixin, CreateView):
    model = ClientSide
    form_class = ClientSideForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('client_side:list')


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
