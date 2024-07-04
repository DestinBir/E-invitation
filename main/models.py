from django.db import models

class Invitation(models.Model):
    email = models.EmailField()
    name = models.CharField(max_length=255)
    
    def __str__(self):
        return f'{self.name} <{self.email}>'
    