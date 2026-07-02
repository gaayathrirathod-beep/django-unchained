from django.db import models
from django.contrib.auth.models import User


class Bounty(models.Model):

    STATUS_CHOICES = [
        ('wanted', 'wanted'),
        ('captured', 'captured'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    target_name = models.CharField(max_length=100)
    reward = models.FloatField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    def __str__(self):
        return self.target_name