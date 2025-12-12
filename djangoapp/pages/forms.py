from django import forms
from .models import login
class loginForm(forms.Form):
    username=forms.CharField(max_length=50)
    password=forms.CharField(max_length=50)
    
    