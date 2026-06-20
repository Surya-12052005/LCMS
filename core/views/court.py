from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import CourtForm
from core.models import Court
from core.utils import DEFAULT_PAGINATE_BY


class CourtListView(LoginRequiredMixin, ListView):
    model = Court
    context_object_name = 'courts'
    paginate_by = DEFAULT_PAGINATE_BY

    def get_queryset(self):
        return self.request.user.courts.all()


class CourtCreateView(LoginRequiredMixin, CreateView):
    model = Court
    form_class = CourtForm
    success_url = reverse_lazy('court:list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class CourtUpdateView(LoginRequiredMixin, UpdateView):
    model = Court
    form_class = CourtForm
    success_url = reverse_lazy('court:list')

    def get_queryset(self):
        return self.request.user.courts.all()


class CourtDeleteView(LoginRequiredMixin, DeleteView):
    model = Court
    success_url = reverse_lazy('court:list')

    def get_queryset(self):
        return self.request.user.courts.all()
