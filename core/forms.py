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
    class Meta:
        model = Case
        exclude = ['user']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')
        super().__init__(*args, **kwargs)

        self.fields['client'].label = ''
        self.fields['client'].widget.attrs.update(
            {
                # "placeholder": "Username",
                'class': 'form-control',
            }
        )

        self.fields['court'].label = ''
        self.fields['court'].widget.attrs.update(
            {
                # "placeholder": "       ",
                'class': 'form-control',
            }
        )

        self.fields['advocate'].label = ''
        self.fields['advocate'].widget.attrs.update(
            {
                # "placeholder": "       ",
                'class': 'form-control',
            }
        )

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

        self.fields['client'].queryset = Client.objects.filter(user=user)
        self.fields['court'].queryset = Court.objects.filter(user=user)
        self.fields['advocate'].queryset = Advocate.objects.filter(user=user)
        self.fields['case_type'].queryset = CaseType.objects.filter(user=user)
        self.fields['client_side'].queryset = ClientSide.objects.filter(user=user)
        self.fields['police_station'].queryset = PoliceStation.objects.filter(user=user)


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
