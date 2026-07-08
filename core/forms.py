from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from core.models import (
    Advocate,
    Case,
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


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'An account with this email address already exists.'
            )

        return email

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].label = ''
        self.fields['username'].widget.attrs.update(
            {
                # "placeholder": "Username",
                'class': 'form-control',
            }
        )

        self.fields['email'].label = ''
        self.fields['email'].widget.attrs.update(
            {
                # "placeholder": "Email",
                'class': 'form-control',
            }
        )
        self.fields['password1'].label = ''
        self.fields['password1'].widget.attrs.update(
            {
                # "placeholder": "Password",
                'class': 'form-control',
            }
        )

        self.fields['password2'].label = ''
        self.fields['password2'].widget.attrs.update(
            {
                # "placeholder": "Confirm Password",
                'class': 'form-control',
            }
        )


class LogInForm(AuthenticationForm):
    error_messages = {
        'invalid_login': 'Incorrect username or password.',
        'inactive': 'This account has been disabled. Please contact support.',
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].label = ''
        self.fields['username'].widget.attrs.update(
            {
                # "placeholder": "Username",
                'class': 'form-control',
            }
        )

        self.fields['password'].label = ''
        self.fields['password'].widget.attrs.update(
            {
                # "placeholder": "Password",
                'class': 'form-control',
            }
        )


class CaseForm(forms.ModelForm):
    # clients = forms.ModelMultipleChoiceField(
    #     queryset=Client.objects.none(),
    #     widget=forms.CheckboxSelectMultiple,
    #     required=True,
    # )

    # primary_client = forms.ModelChoiceField(
    #     queryset=Client.objects.none(),
    #     required=True,
    # )

    # advocates = forms.ModelMultipleChoiceField(
    #     queryset=Advocate.objects.none(),
    #     widget=forms.CheckboxSelectMultiple,
    #     required=True,
    # )

    # primary_advocate = forms.ModelChoiceField(
    #     queryset=Advocate.objects.none(),
    #     required=True,
    # )

    class Meta:
        model = Case
        exclude = ['user']

        widgets = {
            # 'clients': forms.CheckboxSelectMultiple(),
            # 'advocates': forms.CheckboxSelectMultiple(),
            'filing_date': forms.DateInput(attrs={'type': 'date'}),
            'next_hearing_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        # client_qs = Client.objects.filter(user=user).order_by('name')
        # advocate_qs = Advocate.objects.filter(user=user).order_by('name')

        # self.fields['clients'].queryset = client_qs
        # self.fields['primary_client'].queryset = client_qs

        # self.fields['advocates'].queryset = advocate_qs
        # self.fields['primary_advocate'].queryset = advocate_qs

        self.fields['client'].queryset = Client.objects.filter(user=user)
        self.fields['advocate'].queryset = Advocate.objects.filter(user=user)

        self.fields['court'].queryset = Court.objects.filter(user=user)
        self.fields['case_type'].queryset = CaseType.objects.filter(user=user)
        self.fields['client_side'].queryset = ClientSide.objects.filter(user=user)
        self.fields['police_station'].queryset = PoliceStation.objects.filter(user=user)
        self.fields['next_hearing_purpose'].queryset = HearingPurpose.objects.filter(
            user=user
        )

        # # Crispy styling
        # self.helper = FormHelper()
        # self.helper.form_method = 'post'

        # self.helper.layout = Layout(
        #     # Your other case fields here
        #     Row(
        #         Column(
        #             Div(
        #                 Field('clients'),
        #                 css_class='border rounded p-3 overflow-auto',
        #                 css_style='max-height:250px;',
        #             ),
        #             Field('primary_client'),
        #         ),
        #         Column(
        #             Div(
        #                 Field('advocates'),
        #                 css_class='border rounded p-3 overflow-auto',
        #                 css_style='max-height:250px;',
        #             ),
        #             Field('primary_advocate'),
        #         ),
        #     ),
        # )

    # def clean(self):
    #     cleaned_data = super().clean()

    #     clients = cleaned_data.get('clients')
    #     primary_client = cleaned_data.get('primary_client')

    #     advocates = cleaned_data.get('advocates')
    #     primary_advocate = cleaned_data.get('primary_advocate')

    #     if primary_client and primary_client not in clients:
    #         self.add_error(
    #             'primary_client', 'Primary client must be selected in the client list.'
    #         )

    #     if primary_advocate and primary_advocate not in advocates:
    #         self.add_error(
    #             'primary_advocate',
    #             'Primary advocate must be selected in the advocate list.',
    #         )

    #     return cleaned_data

    # def _save_relationships(self, case):
    #     CaseClient.objects.filter(case=case).delete()
    #     CaseAdvocate.objects.filter(case=case).delete()

    #     primary_client = self.cleaned_data['primary_client']
    #     primary_advocate = self.cleaned_data['primary_advocate']

    #     CaseClient.objects.bulk_create(
    #         [
    #             CaseClient(
    #                 case=case,
    #                 client=client,
    #                 is_primary=(client == primary_client),
    #             )
    #             for client in self.cleaned_data['clients']
    #         ]
    #     )

    #     CaseAdvocate.objects.bulk_create(
    #         [
    #             CaseAdvocate(
    #                 case=case,
    #                 advocate=advocate,
    #                 is_primary=(advocate == primary_advocate),
    #             )
    #             for advocate in self.cleaned_data['advocates']
    #         ]
    #     )

    # def save(self, commit=True):
    #     case = super().save(commit=commit)

    #     if commit:
    #         self._save_relationships(case)

    #     return case

    def clean_opposing_counsel_phone(self):
        opposing_counsel_phone = (self.cleaned_data.get("opposing_counsel_phone") or "").strip()

        if opposing_counsel_phone and not opposing_counsel_phone.isdigit():
            raise forms.ValidationError("Phone number must contain only digits.")

        return opposing_counsel_phone


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        exclude = ['user']
        widgets = {
            'case': forms.Select(attrs={'class': 'form-select', 'id': 'id_case'}),
            'expense_type': forms.Select(
                attrs={'class': 'form-select', 'id': 'id_expense_type'}
            ),
            'amount': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                    'min': '0',
                    'placeholder': '0.00',
                    'id': 'id_amount',
                }
            ),
            'expense_date': forms.DateInput(
                attrs={'class': 'form-control', 'type': 'date', 'id': 'id_expense_date'}
            ),
            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'maxlength': 300,
                    'placeholder': 'Enter expense description',
                    'id': 'id_description',
                }
            ),
            'is_reimbursable': forms.CheckboxInput(
                attrs={'class': 'form-check-input', 'id': 'id_is_reimbursable'}
            ),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')
        super().__init__(*args, **kwargs)

        self.fields['case'].queryset = Case.objects.filter(user=user)
        self.fields['expense_type'].queryset = ExpenseType.objects.filter(user=user)


class HearingForm(forms.ModelForm):
    class Meta:
        model = Hearing
        exclude = ['user']

        widgets = {
            'hearing_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')
        super().__init__(*args, **kwargs)

        self.fields['case'].queryset = Case.objects.filter(user=user)


class UserOwnedUniqueContactMixin:
    unique_phone_field = 'phone'
    unique_email_field = 'email'
    unique_user_field = 'user'

    def __init__(self, *args, user, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def clean_phone(self):
        phone = (self.cleaned_data.get("phone") or "").strip()

        if phone and not phone.isdigit():
            raise forms.ValidationError("Phone number must contain only digits.")

        return phone

    def clean(self):
        cleaned_data = super().clean()

        phone = (cleaned_data.get(self.unique_phone_field) or '').strip()
        email = (cleaned_data.get(self.unique_email_field) or '').strip().lower()

        cleaned_data[self.unique_phone_field] = phone
        cleaned_data[self.unique_email_field] = email

        model = self._meta.model

        if phone:
            qs = model.objects.filter(
                **{
                    self.unique_user_field: self.user,
                    self.unique_phone_field: phone,
                }
            )

            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)

            if qs.exists():
                self.add_error(
                    self.unique_phone_field,
                    f'{model._meta.verbose_name} with this phone number already exists.',
                )

        if email:
            qs = model.objects.filter(
                **{
                    self.unique_user_field: self.user,
                    self.unique_email_field: email,
                }
            )

            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)

            if qs.exists():
                self.add_error(
                    self.unique_email_field,
                    f'{model._meta.verbose_name} with this email already exists.',
                )

        return cleaned_data


class ClientForm(UserOwnedUniqueContactMixin, forms.ModelForm):
    class Meta:
        model = Client
        exclude = ['user']
        labels = {
            'is_active': 'Active',
        }
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'phone': forms.TextInput(attrs={
                'inputmode': 'numeric',
                'pattern': '[0-9]*',
            }),
        }


class AdvocateForm(UserOwnedUniqueContactMixin, forms.ModelForm):
    class Meta:
        model = Advocate
        exclude = ['user']
        labels = {
            'is_active': 'Active',
        }
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'phone': forms.TextInput(attrs={
                'inputmode': 'numeric',
                'pattern': '[0-9]*',
            }),
        }


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        exclude = ['user']
        widgets = {
            'payment_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')
        super().__init__(*args, **kwargs)

        self.fields['case'].queryset = Case.objects.filter(user=user)
        self.fields['hearing'].queryset = Hearing.objects.filter(user=user)


# ---------------------------------
# Form Mixin
# ---------------------------------


class UserOwnedUniqueNameMixin:
    """
    Validates that `name` is unique per user, case-insensitively,
    and normalizes whitespace.
    """

    unique_name_field = 'name'
    unique_user_field = 'user'

    def __init__(self, *args, user, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def clean_name(self):
        name = self.cleaned_data[self.unique_name_field].strip()

        queryset = self._meta.model.objects.filter(
            **{
                self.unique_user_field: self.user,
                f'{self.unique_name_field}__iexact': name,
            }
        )

        if self.instance.pk:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise forms.ValidationError(
                f'{self._meta.model._meta.verbose_name} with this name already exists.'
            )

        return name


class HearingPurposeForm(UserOwnedUniqueNameMixin, forms.ModelForm):
    class Meta:
        model = HearingPurpose
        exclude = ['user']
        labels = {
            'is_active': 'Active',
        }


class CourtForm(UserOwnedUniqueNameMixin, forms.ModelForm):
    class Meta:
        model = Court
        exclude = ['user']
        labels = {
            'is_active': 'Active',
        }


class CaseTypeForm(UserOwnedUniqueNameMixin, forms.ModelForm):
    class Meta:
        model = CaseType
        exclude = ['user']
        labels = {
            'is_active': 'Active',
        }


class ExpenseTypeForm(UserOwnedUniqueNameMixin, forms.ModelForm):
    class Meta:
        model = ExpenseType
        exclude = ['user']
        labels = {
            'is_active': 'Active',
        }


class PoliceStationForm(UserOwnedUniqueNameMixin, forms.ModelForm):
    class Meta:
        model = PoliceStation
        exclude = ['user']
        labels = {
            'is_active': 'Active',
        }


class ClientSideForm(UserOwnedUniqueNameMixin, forms.ModelForm):
    class Meta:
        model = ClientSide
        exclude = ['user']
        labels = {
            'is_active': 'Active',
        }
