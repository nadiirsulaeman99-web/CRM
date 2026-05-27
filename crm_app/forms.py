from django import forms
from .models import Record
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.forms.widgets import TextInput, PasswordInput


# User Registeration Form
class Register(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']

# User Authentication From
class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=TextInput)
    password = forms.CharField(widget=PasswordInput)


class CreateRecord(forms.ModelForm):
    class Meta:
        model = Record
        fields= ['first_name', 'last_name', 'phone', 'tall', 'wedight', 'address', 'category']
    
class UpdateRecord(forms.ModelForm):
    class Meta:
        model = Record
        fields = ['first_name', 'last_name', 'phone', 'tall', 'wedight', 'address', 'category']