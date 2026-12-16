from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class StudentRegistrationForm(UserCreationForm):

    first_name = forms.CharField(
        max_length=100,
        required=True,
        label="Student Name"
    )

    email = forms.EmailField(
        required=True,
        label="Email ID"
    )

    username = forms.CharField(
        max_length=50,
        required=True,
        label="Register Number"
    )

    class Meta:
        model = User
        fields = [
            'first_name',
            'username',
            'email',
            'password1',
            'password2'
        ]

    def clean_username(self):
        username = self.cleaned_data['username']

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Register number already exists.")

        return username