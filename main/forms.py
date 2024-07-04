from .models import Invitation
from django import forms

class InvitationForm(forms.ModelForm):
    class Meta:
        model = Invitation
        fields = ['email', 'name']
        labels = {
            'email': 'Email Address',
            'name': 'Name'
        }
        help_texts = {
            'email': 'Please enter the email address of your guest to send',
            'name': 'Please enter the name'
        }
        widgets = {
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'})
        }