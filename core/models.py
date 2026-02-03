from django.db import models
from django.contrib.auth.models import User

CATEGORY_CHOICES = [ 
    ("МУЖСКОЙ", "Мужской"),
    ("ЖЕНСКИЙ", "Женский"),
    ("ДЕТСКИЙ", "Детский"),
    ("UNISEX", "Unisex"),
]

class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.PositiveIntegerField()
    image = models.URLField(max_length=1000)
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES, # Вот тут привязываем список
    )
    
    def __str__(self):
        return f"{self.name} стоит {self.price}$, и категория ({self.category})"
    


