from django.db import models
class Products(models.Model):
    name=models.CharField(max_length=30)
    weight=models.FloatField()
    price=models.IntegerField()
    created_at=models.DateField()
    updated_at=models.DateField()
