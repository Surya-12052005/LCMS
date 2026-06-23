from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
from django.http import QueryDict

from core.forms import CourtForm
from core.models import Court


class CourtListView(LoginRequiredMixin, ListView):
    model = Court
    context_object_name = 'courts'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from django.db.models import Count, Q

        court_stats = self.request.user.courts.aggregate(
            total=Count('id', distinct=True),
            active=Count('id', filter=Q(cases__status='active'), distinct=True),
        )
        total_courts = court_stats['total'] or 0
        active_courts = court_stats['active'] or 0
        inactive_courts = total_courts - active_courts

        if total_courts == 0:
            court_active_percent = 0
            court_inactive_percent = 0
        else:
            court_active_percent = round((active_courts / total_courts * 100), 1)
            court_inactive_percent = round((inactive_courts / total_courts * 100), 1)

        context.update(
            {
                'total_courts': total_courts,
                'active_courts': active_courts,
                'inactive_courts': inactive_courts,
                'court_active_percent': court_active_percent,
                'court_inactive_percent': court_inactive_percent,
            }
        )
        return context

    def get_queryset(self):
        return self.request.user.courts.all()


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
