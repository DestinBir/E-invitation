from django.shortcuts import render
from .models import Invitation
from .forms import InvitationForm


def send_invitation(inv):
    # add an indented block of code here
    pass

def home(request):
    form = InvitationForm()
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            send_invitation(form.instance)
    else:
        form = InvitationForm(request.POST)
        
    return render(request, 'home.html')