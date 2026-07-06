from core.forms import HearingForm
from core.models import Hearing
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class HearingListView(ListView):
    model = Hearing
    icon = 'calendar3-event'

    def get_stats(self):
        return {}

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['table'] = {
            'cols': [
                'Case', 
                'Hearing Date',
                'Purpose',
                'Notes',
            ],
            'fields': [
                'case',
                'hearing_date',
                'purpose_text',
                'notes',
            ]
        }

        return context

    def get_queryset(self):
        return Hearing.objects.filter(user=self.request.user).select_related(
            'case',
            'purpose',
        )


class HearingCreateView(CreateView):
    model = Hearing
    form_class = HearingForm

    template_name = "core/partials/hearing_form.html"


class HearingUpdateView(UpdateView):
    model = Hearing
    form_class = HearingForm

    template_name = "core/partials/hearing_form.html"


class HearingDeleteView(DeleteView):
    model = Hearing
