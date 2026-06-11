from django.db import models
class User(models.Model):
    first_name=models.CharField(max_length=50)
    last_name=models.CharField(max_length=50)
    email=models.EmailField()
    password=models.CharField(max_length=15)
    username=models.CharField(max_length=20)
class Post(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,db_constraint=False)
    text=models.TextField()
    created_at=models.DateField()
    updated_at=models.DateField()
