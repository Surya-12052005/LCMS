from core.filters import HearingPurposesFilter
from core.forms import HearingPurposeForm
from core.models import HearingPurpose
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class HearingPurposeListView(ListView):
    model = HearingPurpose
    filterset_class = HearingPurposesFilter
    icon = 'calendar-heart'


class HearingPurposeCreateView(CreateView):
    model = HearingPurpose
    form_class = HearingPurposeForm


class HearingPurposeUpdateView(UpdateView):
    model = HearingPurpose
    form_class = HearingPurposeForm


class HearingPurposeDeleteView(DeleteView):
    model = HearingPurpose
