from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import CourtForm


class ListView(LoginRequiredMixin, ListView):
    paginate_by = settings.DEFAULT_PAGINATE_BY

    icon = None

    def get_queryset(self):
        return self.model.objects.filter(user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['stats'] = self.get_queryset().aggregate(
            total=Count('id'),
            active=Count('id', filter=Q(is_active=True)),
            inactive=Count('id', filter=Q(is_active=False)),
        )

        context["name"] = self.model._meta.verbose_name
        context["name_plural"] = self.model._meta.verbose_name_plural
        
        context["icon"] = self.icon

        return context


class BaseCreateView(LoginRequiredMixin, CreateView):
    form_class = CourtForm

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('hearing_purpose:list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class BaseUpdateView(LoginRequiredMixin, UpdateView):
    form_class = CourtForm
    success_url = reverse_lazy('hearing_purpose:list')

    def get_queryset(self):
        return self.request.user.hearing_purposes.all()


class BaseDeleteView(LoginRequiredMixin, DeleteView):
    success_url = reverse_lazy('hearing_purpose:list')

    def get_queryset(self):
        return self.request.user.hearing_purposes.all()
