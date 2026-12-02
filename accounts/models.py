from django.db import models

# Create your models here.

class UserRetorna(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    razonsocial = models.CharField(max_length=255, blank=True, null=True)
    cuit = models.CharField(max_length=11, unique=True, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username
