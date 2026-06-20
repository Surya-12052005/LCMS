from core.utils import DEFAULT_PAGINATE_BY
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import ExpenseTypeForm
from core.models import ExpenseType


class ExpenseTypeListView(LoginRequiredMixin, ListView):
    model = ExpenseType
    context_object_name = 'expense_types'
    paginate_by = DEFAULT_PAGINATE_BY

    def get_queryset(self):
        return self.request.user.expense_types.all()


class ExpenseTypeCreateView(LoginRequiredMixin, CreateView):
    model = ExpenseType
    form_class = ExpenseTypeForm
    success_url = reverse_lazy('expense_type:list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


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
