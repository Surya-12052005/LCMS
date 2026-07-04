import django_filters
from django import forms
from core.models import (
    HearingPurpose,
    Court,
    CaseType,
    ExpenseType,
    PoliceStation,
    ClientSide,
)

class BaseNameStatusFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(
        lookup_expr="icontains",
        label="",
        widget=forms.TextInput(
            attrs={
                "class": "form-control form-control-sm",
                "placeholder": "Search name",
                "style": "width: 250px",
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

    def filter_status(self, queryset, name, value):
        if value == "active":
            return queryset.filter(**{name: True})
        elif value == "inactive":
            return queryset.filter(**{name: False})
        return queryset
    

class HearingPurposesFilter(BaseNameStatusFilter):
    class Meta:
        model = HearingPurpose
        fields = []


class CourtFilter(BaseNameStatusFilter):
    class Meta:
        model = Court
        fields = []


class CaseTypeFilter(BaseNameStatusFilter):
    class Meta:
        model = CaseType
        fields = []


class ExpenseTypeFilter(BaseNameStatusFilter):
    class Meta:
        model = ExpenseType
        fields = []


class PoliceStationFilter(BaseNameStatusFilter):
    class Meta:
        model = PoliceStation
        fields = []


class ClientSideFilter(BaseNameStatusFilter):
    class Meta:
        model = ClientSide
        fields = []