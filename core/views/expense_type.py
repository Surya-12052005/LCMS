from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, UpdateView

from core.forms import ExpenseTypeForm
from core.models import ExpenseType
from core.views.base import ListView


class ExpenseTypeListView(ListView):
    model = ExpenseType
    icon = 'tag'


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
