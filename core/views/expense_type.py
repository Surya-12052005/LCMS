from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import ExpenseTypeForm
from core.models import ExpenseType


class ExpenseTypeListView(LoginRequiredMixin, ListView):
    model = ExpenseType
    context_object_name = 'expense_types'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from django.db.models import Count, Q

        stats = self.request.user.expense_types.aggregate(
            total=Count('id', distinct=True),
            active=Count(
                'id', filter=Q(expenses__case__status='active'), distinct=True
            ),
        )
        total_expense_types = stats['total'] or 0
        active_expense_types = stats['active'] or 0
        inactive_expense_types = total_expense_types - active_expense_types

        if total_expense_types == 0:
            active_expense_types_percent = 0
            inactive_expense_types_percent = 0
        else:
            active_expense_types_percent = round(
                (active_expense_types / total_expense_types * 100), 1
            )
            inactive_expense_types_percent = round(
                (inactive_expense_types / total_expense_types * 100), 1
            )

        context.update(
            {
                'total_expense_types': total_expense_types,
                'active_expense_types': active_expense_types,
                'inactive_expense_types': inactive_expense_types,
                'active_expense_types_percent': active_expense_types_percent,
                'inactive_expense_types_percent': inactive_expense_types_percent,
            }
        )
        return context

    def get_queryset(self):
        return self.request.user.expense_types.all()


class ExpenseTypeCreateView(LoginRequiredMixin, CreateView):
    model = ExpenseType
    form_class = ExpenseTypeForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('expense_type:list')


class ExpenseTypeUpdateView(LoginRequiredMixin, UpdateView):
    model = ExpenseType
    form_class = ExpenseTypeForm
    success_url = reverse_lazy('expense_type:list')

    def get_queryset(self):
        return self.request.user.expense_types.all()


class ExpenseTypeDeleteView(LoginRequiredMixin, DeleteView):
    model = ExpenseType
    success_url = reverse_lazy('expense_type:list')

    def get_queryset(self):
        return self.request.user.expense_types.all()
