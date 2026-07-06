from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import IntegrityError
from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.views.generic import (
    CreateView as DjangoCreateView,
)
from django.views.generic import (
    DeleteView as DjangoDeleteView,
)
from django.views.generic import (
    ListView as DjangoListView,
)
from django.views.generic import (
    UpdateView as DjangoUpdateView,
)

from django.http import JsonResponse
from django.template.loader import render_to_string


class UserOwnedMixin:
    """
    Restrict queryset to objects owned by the logged-in user.
    """

    user_field = 'user'

    def get_queryset(self):
        return self.model.objects.filter(**{self.user_field: self.request.user})


class AssignUserMixin:
    """
    Automatically assign the logged-in user when creating an object.
    """

    user_field = 'user'

    def form_valid(self, form):
        setattr(form.instance, self.user_field, self.request.user)
        return super().form_valid(form)


class SuccessUrlMixin:
    """
    Redirect to `next` if provided, otherwise to the model's list page.
    """

    success_namespace = None

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')

        if next_url:
            return next_url

        namespace = (
            self.success_namespace
            or self.model._meta.verbose_name.lower().replace(' ', '_')
        )

        return reverse_lazy(f'{namespace}:list')


class ModelContextMixin:
    """
    Common template context.
    """

    icon = None

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['name'] = self.model._meta.verbose_name
        context['name_plural'] = self.model._meta.verbose_name_plural
        context['icon'] = self.icon

        context['table'] = {
            'cols': ['Name', 'Status'],
            'fields': ['name', 'is_active']
        }

        return context


class CurrentUserFormMixin:
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs


class HandleIntegrityErrorMixin:
    integrity_error_field = 'name'

    def form_valid(self, form):
        try:
            return super().form_valid(form)
        except IntegrityError:
            form.add_error(
                self.integrity_error_field,
                f'{self.model._meta.verbose_name} with this name already exists.',
            )
            return self.form_invalid(form)


class ListView(
    LoginRequiredMixin,
    UserOwnedMixin,
    ModelContextMixin,
    DjangoListView,
):
    paginate_by = settings.DEFAULT_PAGINATE_BY

    filterset_class = None

    def get_stats(self):
        qs = super().get_queryset()
        
        return qs.aggregate(
            total=Count('id'),
            active=Count('id', filter=Q(is_active=True)),
            inactive=Count('id', filter=Q(is_active=False)),
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['stats'] = self.get_stats()

        if self.filterset_class:
            context["filter"] = self.filterset

        query_params = self.request.GET.copy()
        query_params.pop("page", None)
        context["query_params"] = query_params.urlencode()

        return context
    
    def get_queryset(self):
        queryset = super().get_queryset()

        if self.filterset_class:
            self.filterset = self.filterset_class(
                data=self.request.GET or None,
                queryset=queryset,
                request=self.request,
            )
            return self.filterset.qs

        return queryset


class CreateView(
    LoginRequiredMixin,
    CurrentUserFormMixin,
    AssignUserMixin,
    HandleIntegrityErrorMixin,
    SuccessUrlMixin,
    ModelContextMixin,
    DjangoCreateView,
):
    template_name = "core/partials/base_form.html"
    
    def form_valid(self, form):
        super().form_valid(form)
        return JsonResponse({"success": True})

    def form_invalid(self, form):
        html = render_to_string(
            self.template_name,
            {"form": form},
            request=self.request,
        )
        return JsonResponse({"success": False, "html": html})


class UpdateView(
    LoginRequiredMixin,
    UserOwnedMixin,
    CurrentUserFormMixin,
    HandleIntegrityErrorMixin,
    SuccessUrlMixin,
    ModelContextMixin,
    DjangoUpdateView,
):
    template_name = "core/partials/base_form.html"
    
    def form_valid(self, form):
        super().form_valid(form)
        return JsonResponse({"success": True})

    def form_invalid(self, form):
        html = render_to_string(
            self.template_name,
            {"form": form},
            request=self.request,
        )
        return JsonResponse({"success": False, "html": html})


class DeleteView(
    LoginRequiredMixin,
    UserOwnedMixin,
    SuccessUrlMixin,
    DjangoDeleteView,
):
    
    def get(self, request, *args, **kwargs):
        return redirect(self.get_success_url())
