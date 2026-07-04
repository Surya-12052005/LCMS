from django.db.models import Q
from django import forms

import django_filters

from core.models import (
    HearingPurpose,
    Court,
    CaseType,
    ExpenseType,
    PoliceStation,
    ClientSide,
    Client,
    Advocate,
)



class BaseNameStatusFilter(django_filters.FilterSet):
    # Override in subclasses
    search_fields = ("name",)

    search = django_filters.CharFilter(
        method="filter_search",
        label="",
        widget=forms.TextInput(
            attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Search",
                # "style": "width: 250px",
            }
        ),
    )

    status = django_filters.ChoiceFilter(
        field_name="is_active",
        label="Status",
        choices=(
            ("", "All"),
            ("active", "Active"),
            ("inactive", "Inactive"),
        ),
        method="filter_status",
        widget=forms.Select(
            attrs={
                "class": "form-select form-select-sm",
                "style": "width: 100px",
            }
        ),
    )

    def filter_search(self, queryset, name, value):
        if not value:
            return queryset

        query = Q()

        for field in self.search_fields:
            query |= Q(**{f"{field}__icontains": value})

        return queryset.filter(query).distinct()

    def filter_status(self, queryset, name, value):
        if value == "active":
            return queryset.filter(**{name: True})
        elif value == "inactive":
            return queryset.filter(**{name: False})
        return queryset
    

class HearingPurposesFilter(BaseNameStatusFilter):
    class Meta:
        model = HearingPurpose
        fields = ["search", "status"]


class CourtFilter(BaseNameStatusFilter):
    class Meta:
        model = Court
        fields = ["search", "status"]


class CaseTypeFilter(BaseNameStatusFilter):
    class Meta:
        model = CaseType
        fields = ["search", "status"]


class ExpenseTypeFilter(BaseNameStatusFilter):
    class Meta:
        model = ExpenseType
        fields = ["search", "status"]


class PoliceStationFilter(BaseNameStatusFilter):
    class Meta:
        model = PoliceStation
        fields = ["search", "status"]


class ClientSideFilter(BaseNameStatusFilter):
    class Meta:
        model = ClientSide
        fields = ["search", "status"]


class ClientFilter(BaseNameStatusFilter):
    search_fields = (
        "name",
        "phone",
        "email",
        "referred_person",
    )
        
    class Meta:
        model = Client
        fields = ["search", "status"]


class AdvocateFilter(BaseNameStatusFilter):
    search_fields = (
        "name",
        "phone",
        "email",
    )

    class Meta:
        model = Advocate
        fields = ["search", "status"]