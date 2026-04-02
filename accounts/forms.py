from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        u = self.fields['username']
        p = self.fields['password']
        u.widget.attrs.update(
            {
                'placeholder': 'Username',
                'class': 'auth-input',
                'autocomplete': 'username',
            }
        )
        p.widget.attrs.update(
            {
                'placeholder': 'Enter your password',
                'class': 'auth-input js-password',
                'autocomplete': 'current-password',
            }
        )
        u.label = 'Username'
        p.label = 'Password'


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(
        label='First name',
        max_length=150,
        widget=forms.TextInput(attrs={'placeholder': 'First name', 'autocomplete': 'given-name'}),
    )
    last_name = forms.CharField(
        label='Last name',
        max_length=150,
        widget=forms.TextInput(attrs={'placeholder': 'Last name', 'autocomplete': 'family-name'}),
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'placeholder': 'Email', 'autocomplete': 'email'}),
    )
    agree_terms = forms.BooleanField(
        required=True,
        label='',
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Choose a username', 'autocomplete': 'username'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name in ('password1', 'password2', 'agree_terms'):
                continue
            field.widget.attrs.setdefault('class', '')
            field.widget.attrs['class'] = (field.widget.attrs['class'] + ' auth-input').strip()
        p1 = self.fields['password1']
        p2 = self.fields['password2']
        p1.widget.attrs.update(
            {
                'placeholder': 'Enter your password',
                'autocomplete': 'new-password',
                'class': 'auth-input js-password',
            }
        )
        p2.widget.attrs.update(
            {
                'placeholder': 'Confirm your password',
                'autocomplete': 'new-password',
                'class': 'auth-input js-password',
            }
        )
        p1.label = 'Password'
        p2.label = 'Confirm password'
        p1.help_text = ''
        p2.help_text = ''

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user
