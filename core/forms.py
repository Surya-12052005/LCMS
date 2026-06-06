from django.contrib.auth.forms import AuthenticationForm


class CustomAuthenticationForm(AuthenticationForm):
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
