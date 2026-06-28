from django.contrib import admin
from django.db.models import Count, Sum
from django.utils.html import format_html

from .models import (
    Advocate,
    Case,
    CaseAdvocate,
    CaseClient,
    CaseType,
    Client,
    ClientSide,
    Court,
    Expense,
    ExpenseType,
    Hearing,
    HearingPurpose,
    Payment,
    PoliceStation,
)

# ---------------------------------------------------------------------------
# INLINES
# ---------------------------------------------------------------------------


class HearingInline(admin.TabularInline):
    model = Hearing
    extra = 1
    fields = ('hearing_date', 'purpose', 'attendance', 'notes')
    ordering = ('-hearing_date',)
    show_change_link = True


# ---------------------------------------------------------------------------
# CLIENT
# ---------------------------------------------------------------------------


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'name',
        'phone',
        'email',
        'address',
        'referred_person',
        'case_count',
        'created_at',
    )
    search_fields = ('^name', 'phone', 'email')
    ordering = ('name',)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(_case_count=Count('cases'))

    @admin.display(description='Cases', ordering='_case_count')
    def case_count(self, obj):
        return obj._case_count

    def short_address(self, obj):
        return (obj.address[:40] + '...') if obj.address else ''

    short_address.short_description = 'Address'


# ---------------------------------------------------------------------------
# ADVOCATE
# ---------------------------------------------------------------------------


@admin.register(Advocate)
class AdvocateAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'name',
        'phone',
        'email',
        'address',
        'case_count',
        'created_at',
    )
    search_fields = ('^name', 'phone', 'email')
    ordering = ('name',)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(_case_count=Count('cases'))

    @admin.display(description='Cases', ordering='_case_count')
    def case_count(self, obj):
        return obj._case_count


# ---------------------------------------------------------------------------
# COURT
# ---------------------------------------------------------------------------


@admin.register(Court)
class CourtAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'name',
    )
    search_fields = ('name',)
    ordering = ('name',)


# ---------------------------------------------------------------------------
# CASE TYPE
# ---------------------------------------------------------------------------


@admin.register(CaseType)
class CaseTypeAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'name',
    )
    search_fields = ('name',)
    ordering = ('name',)


# ---------------------------------------------------------------------------
# CLIENT SIDE
# ---------------------------------------------------------------------------


@admin.register(ClientSide)
class ClientSideAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'name',
    )
    search_fields = ('name',)
    ordering = ('name',)


# ---------------------------------------------------------------------------
# POLICE STATION
# ---------------------------------------------------------------------------


@admin.register(PoliceStation)
class PoliceStationAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'name',
    )
    search_fields = ('name',)
    ordering = ('name',)


# ---------------------------------------------------------------------------
# CASE ADMIN
# ---------------------------------------------------------------------------


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'case_number',
        'get_clients',
        'court',
        'case_type',
        'status_badge',
        'next_hearing_date',
        'next_hearing_purpose',
        'total_billed_display',
    )
    list_filter = ('status', 'case_type', 'court')
    search_fields = ('case_number', 'cnr_number', 'clients__name', 'advocates__name')
    ordering = ('-created_at',)
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at', 'updated_at')
    autocomplete_fields = (
        'court',
        'case_type',
        'police_station',
        'client_side',
    )
    fieldsets = (
        (
            'Case Identity',
            {
                'fields': (
                    'court',
                    'case_type',
                    'cnr_number',
                    'case_number',
                    'file_name',
                    'under_section',
                    'police_station',
                    'fir_number',
                    'notes',
                    'filing_date',
                    'next_hearing_date',
                    'next_hearing_purpose',
                    'client_side',
                    'status',
                )
            },
        ),
        (
            'Opposing Side',
            {
                'fields': (
                    'opposing_party_name',
                    ('opposing_counsel_name', 'opposing_counsel_phone'),
                )
            },
        ),
        (
            'Billing',
            {
                'fields': (
                    'billing_type',
                    ('fixed_amount', 'per_hearing_amount'),
                )
            },
        ),
    )
    inlines = [HearingInline]

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return (
            qs.select_related('court')
            .prefetch_related('hearings', 'payments', 'clients', 'advocates')
            .annotate(
                total_paid=Sum('payments__amount')  # ✅ FIXED
            )
        )

    @admin.display(description='Clients')
    def get_clients(self, obj):
        return ', '.join([c.name for c in obj.clients.all()])

    # Custom Display Methods
    @admin.display(description='Status')
    def status_badge(self, obj):
        colours = {
            'active': '#28a745',
            'decided': '#dc3545',
            'abandoned': '#6c757d',
        }
        colour = colours.get(obj.status, '#6c757d')

        return format_html(
            '<span style="background:{};color:#fff;padding:2px 8px;'
            'border-radius:4px;font-size:0.85em;">{}</span>',
            colour,
            obj.get_status_display(),
        )

    @admin.display(description='Next Hearing')
    def next_hearing_date(self, obj):
        if obj.next_hearing_date:
            return obj.next_hearing_date.strftime('%d %b %Y')
        return '—'

    @admin.display(description='Billed (₹)', ordering='total_paid')
    def total_billed_display(self, obj):
        total = obj.total_paid
        return f'₹ {total:,.0f}' if total else '—'


# ---------------------------------------------------------------------------
# HEARING
# ---------------------------------------------------------------------------


@admin.register(Hearing)
class HearingAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'case',
        'hearing_date',
        'purpose',
        'attendance',
        'notes',
    )
    list_filter = ('purpose', 'attendance', 'hearing_date')
    search_fields = ('case__case_number', 'case__cnr_number')
    ordering = ('-hearing_date',)
    autocomplete_fields = ('case',)


# ---------------------------------------------------------------------------
# HEARING PURPOSE
# ---------------------------------------------------------------------------


@admin.register(HearingPurpose)
class HearingPurposeAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'name',
    )
    search_fields = ('name',)
    ordering = ('name',)


# ---------------------------------------------------------------------------
# PAYMENT ADMIN
# ---------------------------------------------------------------------------


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'case',
        'amount',
        'payment_date',
        'payment_mode',
        'reference_number',
    )
    list_filter = ('payment_mode', 'payment_date')
    search_fields = ('case__case_number', 'reference_number')
    ordering = ('-payment_date',)
    autocomplete_fields = ('case', 'hearing')


# ---------------------------------------------------------------------------
# EXPENSE TYPE
# ---------------------------------------------------------------------------


@admin.register(ExpenseType)
class ExpenseTypeAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'name',
    )
    search_fields = ('name',)
    ordering = ('name',)


# ---------------------------------------------------------------------------
# EXPENSE ADMIN
# ---------------------------------------------------------------------------


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'case',
        'amount',
        'expense_date',
        'expense_type',
        'is_reimbursable',
    )
    list_filter = ('expense_type', 'is_reimbursable', 'expense_date')
    search_fields = ('case__case_number',)
    ordering = ('-expense_date',)
    autocomplete_fields = ('case', 'expense_type')


@admin.register(CaseClient)
class CaseClientAdmin(admin.ModelAdmin):
    list_display = (
        'case',
        'client',
        'is_primary',
        'created_at',
    )
    search_fields = ('case__case_number',)
    ordering = ('-created_at',)


@admin.register(CaseAdvocate)
class CaseAdvocateAdmin(admin.ModelAdmin):
    list_display = (
        'case',
        'advocate',
        'is_primary',
        'created_at',
    )
    search_fields = ('case__case_number',)
    ordering = ('-created_at',)
