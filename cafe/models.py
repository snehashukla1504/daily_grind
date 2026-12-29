
from django.db import models


class MenuItem(models.Model):

    CATEGORY_CHOICES = [
        ('coffee', 'Coffee & company'),
        ('tea', 'Tea & cool things'),
        ('food', 'A little something'),
        ('dessert', 'For your sweet tooth'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=7, decimal_places=2)
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name
