from core.forms import AdvocateForm
from core.filters import AdvocateFilter
from core.models import Advocate
from core.views.base import CreateView, DeleteView, ListView, UpdateView


class AdvocateListView(ListView):
    model = Advocate
    filterset_class = AdvocateFilter
    icon = 'people'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['table'] = {
            'cols': [
                'Name', 
                'Phone',
                'Email',
                'Address',
                'Status'
            ],
            'fields': [
                'name',
                'phone',
                'email',
                'address',
                'is_active'
            ]
        }

        return context


class AdvocateCreateView(CreateView):
    model = Advocate
    form_class = AdvocateForm


class AdvocateUpdateView(UpdateView):
    model = Advocate
    form_class = AdvocateForm


class AdvocateDeleteView(DeleteView):
    model = Advocate
