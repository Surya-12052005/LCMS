from django.contrib.auth.models import User
from django.db import models
from django.db.models.functions import Lower

# ---------------------------------------------------------------------------
# 1. CLIENT
# ---------------------------------------------------------------------------


class Client(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='clients',
    )
    name = models.CharField(max_length=200, db_index=True)
    phone = models.CharField(
        max_length=10,
        blank=True,
        db_index=True,
    )
    email = models.EmailField(blank=True, db_index=True)
    address = models.TextField(blank=True)
    referred_by = models.CharField(
        max_length=200,
        blank=True,
        null=True,
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Client'
        verbose_name_plural = 'Clients'

        constraints = [
            models.UniqueConstraint(
                fields=['user', 'phone'],
                condition=~models.Q(phone=''),
                name='unique_client_phone',
            ),
            models.UniqueConstraint(
                fields=['user', 'email'],
                condition=~models.Q(email=''),
                name='unique_client_email',
            ),
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        self.name = self.name.strip()
        self.email = (self.email or '').strip().lower()
        super().save(*args, **kwargs)


# ---------------------------------------------------------------------------
# 2. COURT
# ---------------------------------------------------------------------------


class Court(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='courts',
    )
    name = models.CharField(max_length=200)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.name = self.name.strip()
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['name']
        verbose_name = 'Court'
        verbose_name_plural = 'Courts'
        constraints = [
            models.UniqueConstraint(
                Lower('name'),
                'user',
                name='unique_court_name',
            )
        ]

    def __str__(self):
        return self.name


# ---------------------------------------------------------------------------
# 3. ADVOCATE
# ---------------------------------------------------------------------------


class Advocate(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='advocates',
    )
    name = models.CharField(max_length=200, db_index=True)
    phone = models.CharField(
        max_length=10,
        blank=True,
        db_index=True,
    )
    email = models.EmailField(blank=True, db_index=True)
    address = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Advocate'
        verbose_name_plural = 'Advocates'

        constraints = [
            models.UniqueConstraint(
                fields=['user', 'phone'],
                condition=~models.Q(phone=''),
                name='unique_advocate_phone',
            ),
            models.UniqueConstraint(
                fields=['user', 'email'],
                condition=~models.Q(email=''),
                name='unique_advocate_email',
            ),
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        self.name = self.name.strip()
        self.email = (self.email or '').strip().lower()
        super().save(*args, **kwargs)


# ---------------------------------------------------------------------------
# 4. CASE TYPE
# ---------------------------------------------------------------------------


class CaseType(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='case_types',
    )
    name = models.CharField(max_length=200)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.name = self.name.strip()
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['name']
        verbose_name = 'Case Type'
        verbose_name_plural = 'Case Types'
        constraints = [
            models.UniqueConstraint(
                Lower('name'),
                'user',
                name='unique_case_type_name',
            )
        ]

    def __str__(self):
        return self.name


# ---------------------------------------------------------------------------
# 5. CLIENT SIDE
# ---------------------------------------------------------------------------


class ClientSide(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='client_sides',
    )
    name = models.CharField(max_length=200)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.name = self.name.strip()
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['name']
        verbose_name = 'Client Side'
        verbose_name_plural = 'Client Sides'
        constraints = [
            models.UniqueConstraint(
                Lower('name'),
                'user',
                name='unique_client_side_name',
            )
        ]

    def __str__(self):
        return self.name


# ---------------------------------------------------------------------------
# 6. POLICE STATION
# ---------------------------------------------------------------------------


class PoliceStation(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='police_stations',
    )
    name = models.CharField(max_length=200)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.name = self.name.strip()
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['name']
        verbose_name = 'Police Station'
        verbose_name_plural = 'Police Stations'
        constraints = [
            models.UniqueConstraint(
                Lower('name'),
                'user',
                name='unique_police_station_name',
            )
        ]

    def __str__(self):
        return self.name


# ---------------------------------------------------------------------------
# 8. HEARING PURPOSE
# ---------------------------------------------------------------------------


class HearingPurpose(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='hearing_purposes',
    )
    name = models.CharField(max_length=200)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.name = self.name.strip()
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['name']
        verbose_name = 'Hearing Purpose'
        verbose_name_plural = 'Hearing Purposes'
        constraints = [
            models.UniqueConstraint(
                Lower('name'),
                'user',
                name='unique_hearing_purpose_name',
            )
        ]

    def __str__(self):
        return self.name


# ---------------------------------------------------------------------------
# 7. CASE
# ---------------------------------------------------------------------------


class Case(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('decided', 'Decided'),
        ('abandoned', 'Abandoned'),
    ]

    BILLING_TYPE_CHOICES = [
        ('fixed', 'Fixed Fee'),
        ('per_hearing', 'Per Hearing'),
        ('mixed', 'Mixed'),
        ('free', 'Free'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='cases',
    )

    # ---- core ----
    # clients = models.ManyToManyField(Client, through='CaseClient', related_name='cases')
    # advocates = models.ManyToManyField(
    #     Advocate, through='CaseAdvocate', related_name='cases'
    # )

    client = models.ForeignKey(
        Client,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='cases',
    )

    advocate = models.ForeignKey(
        Advocate,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='cases',
    )

    court = models.ForeignKey(Court, on_delete=models.CASCADE, related_name='cases')
    cnr_number = models.CharField(
        max_length=20, blank=True, null=True, verbose_name='CNR number'
    )
    case_number = models.CharField(
        max_length=30,
    )
    file_name = models.CharField(
        max_length=100,
        blank=True,
        null=True,
    )
    case_type = models.ForeignKey(
        CaseType, on_delete=models.CASCADE, related_name='cases'
    )
    client_side = models.ForeignKey(
        ClientSide, on_delete=models.CASCADE, related_name='cases'
    )
    filing_date = models.DateField(blank=True, null=True)

    next_hearing_date = models.DateField(null=True, blank=True)

    next_hearing_purpose = models.ForeignKey(
        HearingPurpose,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='cases',
    )

    next_hearing_purpose_text = models.CharField(
        max_length=255,
        blank=True,
    )

    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='active')
    under_section = models.CharField(
        max_length=500,
        blank=True,
    )
    police_station = models.ForeignKey(
        PoliceStation,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='cases',
    )
    fir_number = models.CharField(
        max_length=20, blank=True, null=True, verbose_name='FIR number'
    )
    notes = models.TextField(blank=True)

    # ---- opposing side (flat) ----
    opposing_party_name = models.CharField(max_length=200, blank=True)
    opposing_counsel_name = models.CharField(max_length=200, blank=True)
    opposing_counsel_phone = models.CharField(max_length=15, blank=True)

    # ---- billing configuration (flat) ----
    billing_type = models.CharField(
        max_length=20, choices=BILLING_TYPE_CHOICES, default='fixed'
    )
    fixed_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        help_text='Total fixed fee agreed for the case',
    )
    per_hearing_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        help_text='Fee charged per hearing appearance',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        create_hearing = False

        if self.pk:
            old = Case.objects.get(pk=self.pk)

            create_hearing = old.next_hearing_date != self.next_hearing_date

        super().save(*args, **kwargs)

        if create_hearing:
            Hearing.objects.create(
                case=self,
                user=self.user,
                hearing_date=old.next_hearing_date,
                purpose_text=old.next_hearing_purpose_text,
            )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Case'
        verbose_name_plural = 'Cases'

        # constraints = [
        #     models.UniqueConstraint(
        #         fields=['case_number', 'court'],
        #         name='unique_case_per_court',
        #     ),
        #     models.UniqueConstraint(
        #         fields=['user', 'cnr_number'],
        #         name='unique_cnr_per_user',
        #         condition=~models.Q(cnr_number=''),
        #     ),
        #     models.UniqueConstraint(
        #         fields=['user', 'file_name'],
        #         name='unique_file_name_per_user',
        #         condition=~models.Q(file_name=''),
        #     ),
        #     models.UniqueConstraint(
        #         fields=['user', 'fir_number'],
        #         name='unique_fir_per_user',
        #         condition=~models.Q(fir_number=''),
        #     ),
        # ]

    def __str__(self):
        # clients = self.clients.all()
        # client_name = clients[0].name if clients else 'N/A'

        # advocates = self.advocates.all()
        # advocate_name = advocates[0].name if advocates else 'N/A'

        # opp_party = self.opposing_party_name or 'N/A'

        # hr_date = self.next_hearing_date or 'No hearing scheduled'

        # return (
        #     f'{self.case_number} - '
        #     f'Client: {client_name} | '
        #     f'Advocate: {advocate_name} | '
        #     f'Opposing Party: {opp_party} | '
        #     f'Next Hearing: {hr_date}'
        # )

        return f'{self.case_number} | {self.file_name}'

    # ---- helper properties ----
    @property
    def total_billed(self):
        """Sum of all payments received for this case."""
        return self.payments.aggregate(total=models.Sum('amount'))['total'] or 0

    @property
    def total_expenses(self):
        """Sum of all expenses recorded for this case."""
        return self.expenses.aggregate(total=models.Sum('amount'))['total'] or 0

    # @property
    # def next_hearing(self):
    #     if not self.next_hearing_date:
    #         return None

    #     return self.hearings.filter(hearing_date=self.next_hearing_date).first()

    # @property
    # def client_names(self):
    #     """Returns a comma-separated string of all client names."""
    #     return ', '.join(client.name for client in self.clients.all()) or '-'

    # @property
    # def advocate_names(self):
    #     """Returns a comma-separated string of all advocate names."""
    #     return ', '.join(advocate.name for advocate in self.advocates.all()) or '-'


# ---------------------------------------------------------------------------
# 7B. CASE CLIENT (through-table for Case <-> Client many-to-many)
# ---------------------------------------------------------------------------


class CaseClient(models.Model):
    """
    Links a Case to one or more Clients.

    Several Indian court cases are filed jointly by multiple
    co-complainants/petitioners (or a firm and its officer), which previously
    caused `case_number` uniqueness violations when each was imported as a
    separate Case row sharing the same case number. This through-table lets a
    single Case row be associated with multiple Client rows instead.
    """

    case = models.ForeignKey(
        Case, on_delete=models.CASCADE, related_name='case_clients'
    )
    client = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name='client_cases'
    )
    is_primary = models.BooleanField(
        default=False,
        help_text='Marks the primary/lead client for this case, if applicable.',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_primary', 'id']
        verbose_name = 'Case Client'
        verbose_name_plural = 'Case Clients'

        constraints = [
            models.UniqueConstraint(
                fields=['case', 'client'], name='unique_case_client'
            )
        ]

    def __str__(self):
        return f'{self.case.case_number} — {self.client.name}'


# ---------------------------------------------------------------------------
# 7C. CASE ADVOCATE (through-table for Case <-> Advocate many-to-many)
# ---------------------------------------------------------------------------


class CaseAdvocate(models.Model):
    """
    Links a Case to one or more Advocates.

    Some cases are handled by more than one advocate (co-counsel on the same
    matter), which previously caused `case_number` uniqueness violations when
    each was imported as a separate Case row sharing the same case number.
    This through-table lets a single Case row be associated with multiple
    Advocate rows instead.
    """

    case = models.ForeignKey(
        Case, on_delete=models.CASCADE, related_name='case_advocates'
    )
    advocate = models.ForeignKey(
        Advocate, on_delete=models.CASCADE, related_name='advocate_cases'
    )
    is_primary = models.BooleanField(
        default=False,
        help_text='Marks the primary/lead advocate for this case, if applicable.',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_primary', 'id']
        verbose_name = 'Case Advocate'
        verbose_name_plural = 'Case Advocates'

        constraints = [
            models.UniqueConstraint(
                fields=['case', 'advocate'], name='unique_case_advocate'
            )
        ]

    def __str__(self):
        return f'{self.case.case_number} — {self.advocate.name}'


# ---------------------------------------------------------------------------
# 8A. HEARING
# ---------------------------------------------------------------------------


class Hearing(models.Model):
    # ATTENDANCE_CHOICES = [
    #     ('present', 'Present'),
    #     ('absent', 'Absent'),
    #     ('adj_court', 'Adjourned by Court'),
    #     ('adj_party', 'Adjourned on Request'),
    # ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='hearings',
    )

    case = models.ForeignKey(
        Case,
        on_delete=models.CASCADE,
        related_name='hearings',
    )

    hearing_date = models.DateField(blank=True, null=True)

    purpose = models.ForeignKey(
        HearingPurpose,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='hearings',
    )

    purpose_text = models.CharField(
        max_length=255,
        blank=True,
    )

    # attendance = models.CharField(
    #     max_length=15, choices=ATTENDANCE_CHOICES, default='present'
    # )

    notes = models.TextField(
        blank=True, help_text='Proceedings, orders passed, submissions made, etc.'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-hearing_date', '-created_at']
        verbose_name = 'Hearing'
        verbose_name_plural = 'Hearings'

    def __str__(self):
        return f'{self.case.case_number} - {self.hearing_date} - {self.purpose_text}'


# ---------------------------------------------------------------------------
# 9. PAYMENT
# ---------------------------------------------------------------------------


class Payment(models.Model):
    PAYMENT_MODE_CHOICES = [
        ('cash', 'Cash'),
        ('upi', 'UPI'),
        ('bank', 'Bank Transfer / NEFT / RTGS'),
        ('cheque', 'Cheque'),
        ('other', 'Other'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='payments',
    )
    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name='payments')
    hearing = models.ForeignKey(
        Hearing,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='payments',
        help_text='Link to a hearing for per-hearing billing; leave blank for fixed fee',
    )
    payment_date = models.DateField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_mode = models.CharField(
        max_length=10, choices=PAYMENT_MODE_CHOICES, default='cash'
    )
    reference_number = models.CharField(
        max_length=100, blank=True, help_text='UTR number, cheque number, UPI ref etc.'
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-payment_date']
        verbose_name = 'Payment'
        verbose_name_plural = 'Payments'

    def __str__(self):
        return f'₹{self.amount} — {self.case.case_number} ({self.payment_date})'


# ---------------------------------------------------------------------------
# 10. EXPENSE TYPE
# ---------------------------------------------------------------------------


class ExpenseType(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='expense_types',
    )
    name = models.CharField(max_length=200)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.name = self.name.strip()
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['name']
        verbose_name = 'Expense Type'
        verbose_name_plural = 'Expense Types'
        constraints = [
            models.UniqueConstraint(
                Lower('name'),
                'user',
                name='unique_expense_type_name',
            )
        ]

    def __str__(self):
        return self.name


# ---------------------------------------------------------------------------
# 10. EXPENSE
# ---------------------------------------------------------------------------


class Expense(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='expenses',
    )
    case = models.ForeignKey(
        'Case',  # Use string reference if Case is defined later or in another app
        on_delete=models.CASCADE,
        related_name='expenses',
    )
    expense_type = models.ForeignKey(
        ExpenseType, on_delete=models.CASCADE, related_name='expenses'
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    expense_date = models.DateField()
    description = models.CharField(max_length=300, blank=True)
    is_reimbursable = models.BooleanField(
        default=True, help_text='Will this expense be charged back to the client?'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-expense_date', '-created_at']
        verbose_name = 'Expense'
        verbose_name_plural = 'Expenses'

    def __str__(self):
        return f'₹{self.amount} [{self.expense_type.name}] — {self.case.case_number} ({self.expense_date})'
