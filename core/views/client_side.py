from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import ClientSideForm
from core.models import ClientSide


class ClientSideListView(LoginRequiredMixin, ListView):
    model = ClientSide
    context_object_name = 'client_sides'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from django.db.models import Count, Q

        stats = self.request.user.client_sides.aggregate(
            total=Count('id', distinct=True),
            active=Count('id', filter=Q(case__status='active'), distinct=True),
        )
        total_client_sides = stats['total'] or 0
        active_client_sides = stats['active'] or 0
        inactive_client_sides = total_client_sides - active_client_sides

        if total_client_sides == 0:
            active_client_sides_percent = 0
            inactive_client_sides_percent = 0
        else:
            active_client_sides_percent = round(
                (active_client_sides / total_client_sides * 100), 1
            )
            inactive_client_sides_percent = round(
                (inactive_client_sides / total_client_sides * 100), 1
            )

        context.update(
            {
                'total_client_sides': total_client_sides,
                'active_client_sides': active_client_sides,
                'inactive_client_sides': inactive_client_sides,
                'active_client_sides_percent': active_client_sides_percent,
                'inactive_client_sides_percent': inactive_client_sides_percent,
            }
        )
        return context

    def get_queryset(self):
        return self.request.user.client_sides.all()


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
