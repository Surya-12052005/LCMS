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

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from django.db.models import Count, Q
        from django.utils import timezone

        now = timezone.now()
        stats = self.request.user.hearing_purposes.aggregate(
            total=Count('id', distinct=True),
            active=Count('id', filter=Q(hearings__case__status='active'), distinct=True),
            new=Count('id', filter=Q(hearings__created_at__year=now.year, hearings__created_at__month=now.month), distinct=True)
        )

        total = stats['total'] or 0
        active = stats['active'] or 0
        new_count = stats['new'] or 0
        inactive = total - active

        if total == 0:
            active_percent = 0.0
            new_percent = 0.0
            inactive_percent = 0.0
        else:
            active_percent = round((active / total * 100), 1)
            new_percent = round((new_count / total * 100), 1)
            inactive_percent = round((inactive / total * 100), 1)

        context.update({
            'total_hearing_purposes': total,
            'active_hearing_purposes': active,
            'active_hearing_purposes_percent': active_percent,
            'new_hearing_purposes_count': new_count,
            'new_hearing_purposes_percent': new_percent,
            'inactive_hearing_purposes': inactive,
            'inactive_hearing_purposes_percent': inactive_percent,
        })
        return context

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
