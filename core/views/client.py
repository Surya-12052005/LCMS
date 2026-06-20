from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import ClientForm
from core.models import Client
from core.utils import DEFAULT_PAGINATE_BY


class ClientListView(LoginRequiredMixin, ListView):
    model = Client
    context_object_name = 'clients'
    paginate_by = DEFAULT_PAGINATE_BY

    def get_queryset(self):
        # Annotating the queryset without causing N+1 queries when iterating in the template.
        return self.request.user.clients.annotate(
            total_cases=Count('cases', distinct=True),
            active_cases_count=Count(
                'cases', filter=Q(cases__status='active'), distinct=True
            ),
        )


class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    form_class = ClientForm
    success_url = reverse_lazy('client:list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class ClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Client
    form_class = ClientForm
    success_url = reverse_lazy('client:list')

    def get_queryset(self):
        return self.request.user.clients.all()


class ClientDeleteView(LoginRequiredMixin, DeleteView):
    model = Client
    success_url = reverse_lazy('client:list')

    def get_queryset(self):
        return self.request.user.clients.all()
