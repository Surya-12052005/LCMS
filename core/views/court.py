from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, UpdateView

from core.forms import CourtForm
from core.models import Court
from core.views.base import ListView


class CourtListView(ListView):
    model = Court
    icon = 'bank'


class CourtCreateView(LoginRequiredMixin, CreateView):
    model = Court
    form_class = CourtForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('court:list')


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
