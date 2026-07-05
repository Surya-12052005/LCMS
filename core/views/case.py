from decimal import Decimal

from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Case as DbCase
from django.db.models import (
    Count,
    DecimalField,
    ExpressionWrapper,
    F,
    IntegerField,
    OuterRef,
    Q,
    Subquery,
    Sum,
    Value,
    When,
)
from django.db.models.functions import Coalesce
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.forms import CaseForm
from core.models import Case, Hearing, Payment
from core.utils import get_current_date


class CaseListView(LoginRequiredMixin, ListView):
    model = Case
    context_object_name = 'cases'
    paginate_by = settings.DEFAULT_PAGINATE_BY

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        today = get_current_date()

        case_stats = self.request.user.cases.aggregate(
            total=Count('id'),
            active=Count('id', filter=Q(status='active')),
            decided=Count('id', filter=Q(status='decided')),
            abandoned=Count('id', filter=Q(status='abandoned')),
            awaited=Count(
                'id',
                filter=Q(status='active') & (
                    Q(next_hearing_date__isnull=True) |
                    Q(next_hearing_date__lt=today)
                ),
            ),
        )

        context.update(case_stats)
        context["today_date"] = today.strftime("%Y-%m-%d")

        query_params = self.request.GET.copy()
        query_params.pop("page", None)
        context["query_params"] = query_params.urlencode()

        return context

    def get_queryset(self):
        latest_hearing = Hearing.objects.filter(case=OuterRef('pk')).order_by(
            '-hearing_date'
        )

        payment_subquery = (
            Payment.objects.filter(case=OuterRef('pk'))
            .values('case')
            .annotate(total=Sum('amount'))
            .values('total')
        )

        hearing_count_subquery = (
            Hearing.objects.filter(case=OuterRef('pk'))
            .values('case')
            .annotate(total=Count('id'))
            .values('total')
        )

        queryset = (
            self.request.user.cases.select_related(
                'client',
                'advocate',
                'court',
                'case_type',
                'client_side',
                'police_station',
                'next_hearing_purpose',
            )
            .annotate(
                last_hearing_date=Subquery(latest_hearing.values('hearing_date')[:1]),
                total_paid=Coalesce(
                    Subquery(payment_subquery, output_field=DecimalField()),
                    Value(
                        Decimal('0.00'),
                        output_field=DecimalField(max_digits=12, decimal_places=2),
                    ),
                ),
                hearing_count=Coalesce(
                    Subquery(hearing_count_subquery, output_field=IntegerField()),
                    Value(0),
                ),
            )
            .annotate(
                total_bill=DbCase(
                    When(
                        billing_type='free',
                        then=Value(
                            Decimal('0.00'),
                            output_field=DecimalField(max_digits=12, decimal_places=2),
                        ),
                    ),
                    When(
                        billing_type='fixed',
                        then=F('fixed_amount'),
                    ),
                    When(
                        billing_type='hearing',
                        then=ExpressionWrapper(
                            F('per_hearing_amount') * F('hearing_count'),
                            output_field=DecimalField(max_digits=12, decimal_places=2),
                        ),
                    ),
                    When(
                        billing_type='mixed',
                        then=ExpressionWrapper(
                            F('fixed_amount')
                            + F('per_hearing_amount') * F('hearing_count'),
                            output_field=DecimalField(max_digits=12, decimal_places=2),
                        ),
                    ),
                    default=Value(0),
                    output_field=DecimalField(max_digits=12, decimal_places=2),
                )
            )
            .annotate(
                amount_due=ExpressionWrapper(
                    F('total_bill') - F('total_paid'),
                    output_field=DecimalField(max_digits=12, decimal_places=2),
                )
            )
        )

        # search = self.request.GET.get("q")

        # if search:
        #     queryset = queryset.filter(
        #         Q(case_number__icontains=search)
        #         | Q(cnr_number__icontains=search)
        #         | Q(file_name__icontains=search)
        #         | Q(client__name__icontains=search)
        #         | Q(advocate__name__icontains=search)
        #         | Q(court__name__icontains=search)
        #         | Q(case_type__name__icontains=search)
        #         | Q(notes__icontains=search)
        #     )

        hearing_date = self.request.GET.get('hearing_date')
        status = self.request.GET.get('status')
        hearing_date__lt = self.request.GET.get('hearing_date__lt')
        client_id = self.request.GET.get('client_id')
        advocate_id = self.request.GET.get('advocate_id')

        court_id = self.request.GET.get('court_id')
        casetype_id = self.request.GET.get('casetype_id')
        policestation_id = self.request.GET.get('policestation_id')
        clientside_id = self.request.GET.get('clientside_id')


        if hearing_date__lt:
            queryset = queryset.filter(
                Q(status='active')
                & (
                    Q(next_hearing_date__isnull=True)
                    | Q(next_hearing_date__lt=hearing_date__lt)
                )
            )

        if hearing_date:
            queryset = queryset.filter(next_hearing_date=hearing_date)

        if status:
            queryset = queryset.filter(status=status)

        if client_id:
            queryset = queryset.filter(client_id=client_id)

        if advocate_id:
            queryset = queryset.filter(advocate_id=advocate_id)

        if court_id:
            queryset = queryset.filter(court_id=court_id)

        if casetype_id:
            queryset = queryset.filter(case_type_id=casetype_id)

        if policestation_id:
            queryset = queryset.filter(police_station_id=policestation_id)

        if clientside_id:
            queryset = queryset.filter(client_side_id=clientside_id)

        return queryset.order_by(
            F('next_hearing_date').asc(nulls_last=True),
            '-created_at',
        )


class CaseFormMixin:
    form_class = CaseForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs


class CaseCreateView(
    LoginRequiredMixin,
    CaseFormMixin,
    CreateView,
):
    model = Case

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['name'] = self.model._meta.verbose_name
        context['name_plural'] = self.model._meta.verbose_name_plural

        return context

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('case:list')


class CaseUpdateView(
    LoginRequiredMixin,
    CaseFormMixin,
    UpdateView,
):
    model = Case

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['name'] = self.model._meta.verbose_name
        context['name_plural'] = self.model._meta.verbose_name_plural

        return context
    
    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        return next_url or reverse_lazy('case:list')

    def get_queryset(self):
        return self.request.user.cases.all()


class CaseDeleteView(LoginRequiredMixin, DeleteView):
    model = Case
    success_url = reverse_lazy('case:list')

    def get_queryset(self):
        return self.request.user.cases.all()
