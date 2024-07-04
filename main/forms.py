from .models import Invitation
from django import forms

class InvitationForm(forms.ModelForm):
    class Meta:
        model = Invitation
        fields = ['email', 'name']
        labels = {
            'email': 'Adresse mail',
            'name': 'Noms'
        }
        widgets = {
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'luminoustchacha@ucbukavu.com'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Luminous Tcha-Tcha'})
        }