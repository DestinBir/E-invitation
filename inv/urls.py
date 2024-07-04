from django.contrib import admin
from django.urls import path
from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('generate_invitations_pdf/', generate_invitations_pdf, name='generate_invitations_pdf'),
]
