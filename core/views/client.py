from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import ClientForm
from core.models import Client


from django.db.models import Count, Q

class ClientListView(LoginRequiredMixin, ListView):
    model = Client
    context_object_name = 'clients'

    def get_queryset(self):
        # Annotating the queryset is the most efficient way to get per-client stats
        # without causing N+1 queries when iterating in the template.
        return self.request.user.clients.annotate(
            total_cases=Count('cases', distinct=True),
            active_cases_count=Count('cases', filter=Q(cases__status='active'), distinct=True)
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Base queryset for aggregate stats
        base_qs = self.request.user.clients.all()
        
        total_clients = base_qs.count()
        # Most efficient query for counting clients who have at least one active case
        active_clients = base_qs.filter(cases__status='active').distinct().count()
        
        percent = int((active_clients / total_clients) * 100) if total_clients > 0 else 0
        
        context['total_clients'] = total_clients
        context['active_clients'] = active_clients
        context['client_active_percent'] = percent
        
        return context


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
