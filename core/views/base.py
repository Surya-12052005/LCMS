from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

# from django.utils.text import camel_case_to_spaces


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

        context['name'] = self.model._meta.verbose_name
        context['name_plural'] = self.model._meta.verbose_name_plural

        context['icon'] = self.icon

        return context


class CreateView(LoginRequiredMixin, CreateView):
    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        if next_url:
            return next_url

        # namespace = camel_case_to_spaces(
        #     self.model._meta.object_name
        # ).replace(" ", "_")

        namespace = self.model._meta.verbose_name.lower().replace(' ', '_')

        return reverse_lazy(f'{namespace}:list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class UpdateView(LoginRequiredMixin, UpdateView):
    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        if next_url:
            return next_url

        namespace = self.model._meta.verbose_name.lower().replace(' ', '_')

        return reverse_lazy(f'{namespace}:list')

    def get_queryset(self):
        return self.model.objects.filter(user=self.request.user)


class DeleteView(LoginRequiredMixin, DeleteView):
    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        if next_url:
            return next_url

        namespace = self.model._meta.verbose_name.lower().replace(' ', '_')

        return reverse_lazy(f'{namespace}:list')

    def get_queryset(self):
        return self.model.objects.filter(user=self.request.user)
