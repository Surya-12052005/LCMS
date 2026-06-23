from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import AdvocateForm
from core.models import Advocate
from core.utils import DEFAULT_PAGINATE_BY, get_annotated_advocates


class AdvocateListView(LoginRequiredMixin, ListView):
    model = Advocate
    context_object_name = 'advocates'
    paginate_by = DEFAULT_PAGINATE_BY

    def get_queryset(self):
        return get_annotated_advocates(self.request.user.advocates.all())


class AdvocateCreateView(LoginRequiredMixin, CreateView):
    model = Advocate
    form_class = AdvocateForm
    success_url = reverse_lazy('advocate:list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class AdvocateUpdateView(LoginRequiredMixin, UpdateView):
    model = Advocate
    form_class = AdvocateForm
    success_url = reverse_lazy('advocate:list')

    def get_queryset(self):
        return self.request.user.advocates.all()


class AdvocateDeleteView(LoginRequiredMixin, DeleteView):
    model = Advocate
    success_url = reverse_lazy('advocate:list')

    def get_queryset(self):
        return self.request.user.advocates.all()
