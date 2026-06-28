from core.forms import AdvocateForm
from core.models import Advocate
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class AdvocateListView(ListView):
    model = Advocate
    icon = 'people'


class AdvocateCreateView(CreateView):
    model = Advocate
    form_class = AdvocateForm


class AdvocateUpdateView(UpdateView):
    model = Advocate
    form_class = AdvocateForm


class AdvocateDeleteView(DeleteView):
    model = Advocate

