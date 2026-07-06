from core.forms import AdvocateForm
from core.filters import AdvocateFilter
from core.models import Advocate
from django.db.models import Count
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
                'Case Count',
                'Status'
            ],
            'fields': [
                'name',
                'phone',
                'email',
                'address',
                'case_count',
                'is_active'
            ]
        }

        return context

    def get_queryset(self):
        qs = super().get_queryset()
        return qs.annotate(case_count=Count("cases"))


class AdvocateCreateView(CreateView):
    model = Advocate
    form_class = AdvocateForm

    template_name = "core/partials/form.html"


class AdvocateUpdateView(UpdateView):
    model = Advocate
    form_class = AdvocateForm

    template_name = "core/partials/form.html"


class AdvocateDeleteView(DeleteView):
    model = Advocate
