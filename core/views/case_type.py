from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, UpdateView

from core.forms import CaseTypeForm
from core.models import CaseType
from core.views.base import ListView


class CaseTypeListView(ListView):
    model = CaseType
    icon = 'card-text'


class CaseTypeCreateView(LoginRequiredMixin, CreateView):
    model = CaseType
    form_class = CaseTypeForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('case_type:list')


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
