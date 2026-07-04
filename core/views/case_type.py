from core.forms import CaseTypeForm
from core.filters import CaseTypeFilter
from core.models import CaseType
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class CaseTypeListView(ListView):
    model = CaseType
    filterset_class = CaseTypeFilter
    icon = 'card-text'


class CaseTypeCreateView(CreateView):
    model = CaseType
    form_class = CaseTypeForm


class CaseTypeUpdateView(UpdateView):
    model = CaseType
    form_class = CaseTypeForm


class CaseTypeDeleteView(DeleteView):
    model = CaseType
