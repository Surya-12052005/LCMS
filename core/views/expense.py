from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import ExpenseForm
from core.models import Expense


class ExpenseListView(LoginRequiredMixin, ListView):
    model = Expense
    context_object_name = 'expenses'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from django.db.models import Count, Q, Sum
        from django.utils import timezone

        now = timezone.now()
        expense_stats = self.request.user.expenses.aggregate(
            total_count=Count('id', distinct=True),
            total_amount=Sum('amount'),
            month_count=Count(
                'id',
                filter=Q(expense_date__year=now.year, expense_date__month=now.month),
                distinct=True,
            ),
            month_amount=Sum(
                'amount',
                filter=Q(expense_date__year=now.year, expense_date__month=now.month),
            ),
        )
        context.update(
            {
                'total_expenses': expense_stats['total_count'] or 0,
                'expenses_total_amount': expense_stats['total_amount'] or 0,
                'expenses_month_count': expense_stats['month_count'] or 0,
                'expenses_month_amount': expense_stats['month_amount'] or 0,
            }
        )
        return context

    def get_queryset(self):
        return self.request.user.expenses.all()


class ExpenseCreateView(LoginRequiredMixin, CreateView):
    model = Expense
    form_class = ExpenseForm
    success_url = reverse_lazy('expense:list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class ExpenseUpdateView(LoginRequiredMixin, UpdateView):
    model = Expense
    form_class = ExpenseForm
    success_url = reverse_lazy('expense:list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def get_queryset(self):
        return self.request.user.expenses.all()


class ExpenseDeleteView(LoginRequiredMixin, DeleteView):
    model = Expense
    success_url = reverse_lazy('expense:list')

    def get_queryset(self):
        return self.request.user.expenses.all()
