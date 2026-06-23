from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from django.utils import timezone

from core.models import (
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
    clients = forms.ModelMultipleChoiceField(
        queryset=Client.objects.none(), required=True
    )
    primary_client = forms.ModelChoiceField(
        queryset=Client.objects.none(),
        required=False,
        help_text=(
            'Select the primary client (optional). '
            'If not selected, the first client will be made primary.'
        ),
    )
    advocates = forms.ModelMultipleChoiceField(
        queryset=Advocate.objects.none(), required=False
    )
    primary_advocate = forms.ModelChoiceField(
        queryset=Advocate.objects.none(),
        required=False,
        help_text=(
            'Select the primary advocate (optional). '
            'If not selected, the first advocate will be made primary.'
        ),
    )

    class Meta:
        model = Case
        exclude = ['user']

        widgets = {
            'filing_date': forms.DateInput(attrs={'type': 'date'}),
            'next_hearing_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')
        super().__init__(*args, **kwargs)

        # self.fields['client'].label = ''
        # self.fields['client'].widget.attrs.update(
        #     {
        #         # "placeholder": "Username",
        #         'class': 'form-control',
        #     }
        # )

        self.fields['court'].label = ''
        self.fields['court'].widget.attrs.update(
            {
                # "placeholder": "       ",
                'class': 'form-control',
            }
        )

        # self.fields['advocate'].label = ''
        # self.fields['advocate'].widget.attrs.update(
        #     {
        #         # "placeholder": "       ",
        #         'class': 'form-control',
        #     }
        # )

        self.fields['case_type'].label = ''
        self.fields['case_type'].widget.attrs.update(
            {
                # "placeholder": "       ",
                'class': 'form-control',
            }
        )

        self.fields['police_station'].label = ''
        self.fields['police_station'].widget.attrs.update(
            {
                # "placeholder": "       ",
                'class': 'form-control',
            }
        )

        self.fields['client_side'].label = ''
        self.fields['client_side'].widget.attrs.update(
            {
                # "placeholder": "       ",
                'class': 'form-control',
            }
        )

        self.fields['clients'].queryset = Client.objects.filter(user=user)
        self.fields['clients'].widget.attrs.update({'class': 'form-select', 'size': 10})
        self.fields['primary_client'].queryset = Client.objects.filter(user=user)
        self.fields['advocates'].queryset = Advocate.objects.filter(user=user)
        self.fields['advocates'].widget.attrs.update(
            {'class': 'form-select', 'size': 10}
        )
        self.fields['primary_advocate'].queryset = Advocate.objects.filter(user=user)
        self.fields['court'].queryset = Court.objects.filter(user=user)
        self.fields['case_type'].queryset = CaseType.objects.filter(user=user)
        self.fields['client_side'].queryset = ClientSide.objects.filter(user=user)
        self.fields['police_station'].queryset = PoliceStation.objects.filter(user=user)


    def clean_filing_date(self):
        filing_date = self.cleaned_data.get('filing_date')

        if filing_date and filing_date > timezone.now().date():
            raise forms.ValidationError(
                'Filing date cannot be in the future.'
            )

        return filing_date
    
    

        if self.instance.pk:
            self.initial['clients'] = self.instance.clients.all()
            prim_c = self.instance.case_clients.filter(is_primary=True).first()
            if prim_c:
                self.initial['primary_client'] = prim_c.client

            self.initial['advocates'] = self.instance.advocates.all()
            prim_a = self.instance.case_advocates.filter(is_primary=True).first()
            if prim_a:
                self.initial['primary_advocate'] = prim_a.advocate

    def save(self, commit=True):
        case = super().save(commit=False)
        if commit:
            case.save()

            # Sync Clients
            selected_clients = list(self.cleaned_data.get('clients', []))
            primary_client = self.cleaned_data.get('primary_client')

            if primary_client and primary_client not in selected_clients:
                selected_clients.append(primary_client)
            if not primary_client and selected_clients:
                primary_client = selected_clients[0]

            case.case_clients.exclude(client__in=selected_clients).delete()
            for c in selected_clients:
                CaseClient.objects.update_or_create(
                    case=case, client=c, defaults={'is_primary': (c == primary_client)}
                )

            # Sync Advocates
            selected_advocates = list(self.cleaned_data.get('advocates', []))
            primary_advocate = self.cleaned_data.get('primary_advocate')

            if primary_advocate and primary_advocate not in selected_advocates:
                selected_advocates.append(primary_advocate)
            if not primary_advocate and selected_advocates:
                primary_advocate = selected_advocates[0]

            case.case_advocates.exclude(advocate__in=selected_advocates).delete()
            for a in selected_advocates:
                CaseAdvocate.objects.update_or_create(
                    case=case,
                    advocate=a,
                    defaults={'is_primary': (a == primary_advocate)},
                )
        return case


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        exclude = ['user']


class CourtForm(forms.ModelForm):
    class Meta:
        model = Court
        exclude = ['user']


class AdvocateForm(forms.ModelForm):
    class Meta:
        model = Advocate
        exclude = ['user']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

        if 'address' in self.fields:
            self.fields['address'].widget.attrs.update(
                {'class': 'form-control', 'rows': 3}
            )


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
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')
        super().__init__(*args, **kwargs)

        self.fields['case'].queryset = Case.objects.filter(user=user)


class HearingPurposeForm(forms.ModelForm):
    class Meta:
        model = HearingPurpose
        exclude = ['user']


class ExpenseTypeForm(forms.ModelForm):
    class Meta:
        model = ExpenseType
        exclude = ['user']


class CaseTypeForm(forms.ModelForm):
    class Meta:
        model = CaseType
        exclude = ['user']


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        exclude = ['user']
        widgets = {
            'payment_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')
        super().__init__(*args, **kwargs)

        self.fields['case'].queryset = Case.objects.filter(user=user)
        self.fields['hearing'].queryset = Hearing.objects.filter(user=user)


class PoliceStationForm(forms.ModelForm):
    class Meta:
        model = PoliceStation
        exclude = ['user']


class ClientSideForm(forms.ModelForm):
    class Meta:
        model = ClientSide
        exclude = ['user']
