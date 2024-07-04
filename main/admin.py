from django.contrib import admin
from . models import Invitation

admin.site.site_header = 'Invitation Management System'
admin.site.site_title = 'Invitation Management System'
admin.site.index_title = 'Welcome to Invitation Management System'
admin.site.register(Invitation)