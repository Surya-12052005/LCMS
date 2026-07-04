from core.forms import CourtForm
from core.filters import CourtFilter
from core.models import Court
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class CourtListView(ListView):
    model = Court
    filterset_class = CourtFilter
    icon = 'bank'


class CourtCreateView(CreateView):
    model = Court
    form_class = CourtForm


class CourtUpdateView(UpdateView):
    model = Court
    form_class = CourtForm


class CourtDeleteView(DeleteView):
    model = Court
