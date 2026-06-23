from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import ClientForm
from core.models import Client
from core.utils import get_annotated_clients


class ClientListView(LoginRequiredMixin, ListView):
    model = Client
    context_object_name = 'clients'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from django.utils import timezone

        now = timezone.now()
        client_stats = self.request.user.clients.aggregate(
            total=Count('id', distinct=True),
            active=Count('id', filter=Q(cases__status='active'), distinct=True),
            new=Count(
                'id',
                filter=Q(created_at__year=now.year, created_at__month=now.month),
                distinct=True,
            ),
        )
        total_clients = client_stats['total'] or 0
        active_clients = client_stats['active'] or 0
        new_clients_count = client_stats['new'] or 0

        if total_clients == 0:
            client_active_percent = 0
        else:
            client_active_percent = round((active_clients / total_clients * 100), 1)

        context.update(
            {
                'total_clients': total_clients,
                'active_clients': active_clients,
                'client_active_percent': client_active_percent,
                'new_clients_count': new_clients_count,
            }
        )
        return context

    def get_queryset(self):
        # Annotating the queryset using utility to avoid N+1 queries.
        return get_annotated_clients(self.request.user.clients.all())


class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    form_class = ClientForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('client:list')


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
