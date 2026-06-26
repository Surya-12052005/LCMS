from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import CaseTypeForm
from core.models import CaseType


class CaseTypeListView(LoginRequiredMixin, ListView):
    model = CaseType
    context_object_name = 'case_types'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from django.db.models import Count, Q

        casetype_stats = self.request.user.case_types.aggregate(
            total=Count('id', distinct=True),
            active=Count('id', filter=Q(case__status='active'), distinct=True),
        )
        total_case_types = casetype_stats['total'] or 0
        active_case_types = casetype_stats['active'] or 0
        inactive_case_types = total_case_types - active_case_types

        if total_case_types == 0:
            active_case_types_percent = 0
            inactive_case_types_percent = 0
        else:
            active_case_types_percent = round(
                (active_case_types / total_case_types * 100), 1
            )
            inactive_case_types_percent = round(
                (inactive_case_types / total_case_types * 100), 1
            )

        context.update(
            {
                'total_case_types': total_case_types,
                'active_case_types': active_case_types,
                'inactive_case_types': inactive_case_types,
                'active_case_types_percent': active_case_types_percent,
                'inactive_case_types_percent': inactive_case_types_percent,
            }
        )
        return context

    def get_queryset(self):
        return self.request.user.case_types.all()


class CaseTypeCreateView(LoginRequiredMixin, CreateView):
    model = CaseType
    form_class = CaseTypeForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('case_type:list')


class CaseTypeUpdateView(LoginRequiredMixin, UpdateView):
    model = CaseType
    form_class = CaseTypeForm
    success_url = reverse_lazy('case_type:list')

    def get_queryset(self):
        return self.request.user.case_types.all()


class CaseTypeDeleteView(LoginRequiredMixin, DeleteView):
    model = CaseType
    success_url = reverse_lazy('case_type:list')

    def get_queryset(self):
        return self.request.user.case_types.all()
