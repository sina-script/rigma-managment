from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator

class Customer(models.Model):
    national_code=models.CharField(max_length=10,blank=False,default="0000000000",unique=True)
    firstname=models.CharField(max_length=100,blank=False)
    lastname=models.CharField(max_length=100,blank=False)
    age=models.IntegerField(validators=[MinValueValidator(5),MaxValueValidator(120)])
    phone=models.CharField(max_length=11)


class Product(models.Model):
    title=models.CharField(max_length=100,blank=False)
    description=models.TextField(max_length=200)
    price=models.PositiveIntegerField(blank=False)
    inventory=models.PositiveIntegerField(blank=False)
    

