from django.db import models

# Create your models here.

class User(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    is_checked_in = models.BooleanField(default=False)
    checkin_time = models.DateTimeField(null=True, blank=True)
