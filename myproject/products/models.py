from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=10)
    price = models.IntegerField(default=0)
    quantity = models.IntegerField(default=0)
    category = models.CharField(max_length=10)
    image = models.ImageField(upload_to='images/')
    
    def __str__(self):
        return self.name