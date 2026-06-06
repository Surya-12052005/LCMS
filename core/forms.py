from django.contrib.auth.forms import AuthenticationForm


class CustomAuthenticationForm(AuthenticationForm):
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
