from core.forms import HearingForm
from core.models import Hearing
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class HearingListView(ListView):
    model = Hearing
    icon = 'calendar-event'

    def get_stats(self):
        return {}

    def get_queryset(self):
        return (
            Hearing.objects
            .filter(user=self.request.user)
            .select_related(
                "case",
                "purpose",
            )
        )


class HearingCreateView(CreateView):
    model = Hearing
    form_class = HearingForm


class HearingUpdateView(UpdateView):
    model = Hearing
    form_class = HearingForm


class HearingDeleteView(DeleteView):
    model = Hearing
