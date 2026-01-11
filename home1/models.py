from django.db import models

# Create your models here.

class Phone(models.Model):
    number = models.IntegerField()
    user_name = models.CharField(max_length=100)
