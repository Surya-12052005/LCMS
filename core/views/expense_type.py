from core.filters import ExpenseTypeFilter
from core.forms import ExpenseTypeForm
from core.models import ExpenseType
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class ExpenseTypeListView(ListView):
    model = ExpenseType
    filterset_class = ExpenseTypeFilter
    icon = 'tag'


class ExpenseTypeCreateView(CreateView):
    model = ExpenseType
    form_class = ExpenseTypeForm


class ExpenseTypeUpdateView(UpdateView):
    model = ExpenseType
    form_class = ExpenseTypeForm


class ExpenseTypeDeleteView(DeleteView):
    model = ExpenseType
