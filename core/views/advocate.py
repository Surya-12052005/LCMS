from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import AdvocateForm
from core.models import Advocate
from core.utils import get_annotated_advocates


class AdvocateListView(LoginRequiredMixin, ListView):
    model = Advocate
    context_object_name = 'advocates'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from django.db.models import Count, Q
        from django.utils import timezone

        now = timezone.now()
        advocate_stats = self.request.user.advocates.aggregate(
            total=Count('id', distinct=True),
            active=Count('id', filter=Q(cases__status='active'), distinct=True),
            new=Count(
                'id',
                filter=Q(created_at__year=now.year, created_at__month=now.month),
                distinct=True,
            ),
        )
        total_advocates = advocate_stats['total'] or 0
        active_advocates = advocate_stats['active'] or 0
        new_advocates_count = advocate_stats['new'] or 0

        if total_advocates == 0:
            advocate_active_percent = 0
        else:
            advocate_active_percent = round(
                (active_advocates / total_advocates * 100), 1
            )

        context.update(
            {
                'total_advocates': total_advocates,
                'active_advocates': active_advocates,
                'advocate_active_percent': advocate_active_percent,
                'new_advocates_count': new_advocates_count,
            }
        )
        return context

    def get_queryset(self):
        return get_annotated_advocates(self.request.user.advocates.all())


class AdvocateCreateView(LoginRequiredMixin, CreateView):
    model = Advocate
    form_class = AdvocateForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('advocate:list')


class AdvocateUpdateView(LoginRequiredMixin, UpdateView):
    model = Advocate
    form_class = AdvocateForm
    success_url = reverse_lazy('advocate:list')

    def get_queryset(self):
        return self.request.user.advocates.all()


class AdvocateDeleteView(LoginRequiredMixin, DeleteView):
    model = Advocate
    success_url = reverse_lazy('advocate:list')

    def get_queryset(self):
        return self.request.user.advocates.all()
