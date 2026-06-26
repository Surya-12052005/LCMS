from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import CourtForm
from core.models import Court


class CourtListView(LoginRequiredMixin, ListView):
    model = Court
    # context_object_name = 'courts'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_queryset(self):
        return self.request.user.courts.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['stats'] = self.get_queryset().aggregate(
            total=Count('id'),
            active=Count('id', filter=Q(is_active=True)),
            inactive=Count('id', filter=Q(is_active=False)),
        )

        context["name"] = 'Courts'
        context["icon"] = 'bank'

        return context

class CourtCreateView(LoginRequiredMixin, CreateView):
    model = Court
    form_class = CourtForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('court:list')


class CourtUpdateView(LoginRequiredMixin, UpdateView):
    model = Court
    form_class = CourtForm
    success_url = reverse_lazy('court:list')

    def get_queryset(self):
        return self.request.user.courts.all()


class CourtDeleteView(LoginRequiredMixin, DeleteView):
    model = Court
    success_url = reverse_lazy('court:list')

    def get_queryset(self):
        return self.request.user.courts.all()
