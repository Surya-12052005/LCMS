from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import CaseTypeForm
from core.models import CaseType
from core.utils import DEFAULT_PAGINATE_BY


class CaseTypeListView(LoginRequiredMixin, ListView):
    model = CaseType
    context_object_name = 'case_types'
    paginate_by = DEFAULT_PAGINATE_BY

    def get_queryset(self):
        return self.request.user.case_types.all()


class CaseTypeCreateView(LoginRequiredMixin, CreateView):
    model = CaseType
    form_class = CaseTypeForm
    success_url = reverse_lazy('case_type:list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class CaseTypeUpdateView(LoginRequiredMixin, UpdateView):
    model = CaseType
    form_class = CaseTypeForm
    success_url = reverse_lazy('case_type:list')

    def get_queryset(self):
        return self.request.user.case_types.all()


class CaseTypeDeleteView(LoginRequiredMixin, DeleteView):
    model = CaseType
    success_url = reverse_lazy('case_type:list')

    def get_queryset(self):
        return self.request.user.case_types.all()
