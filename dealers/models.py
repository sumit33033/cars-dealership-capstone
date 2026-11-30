from django.db import models
from django.contrib.auth.models import User
class Dealer(models.Model):
 name=models.CharField(max_length=200)
 city=models.CharField(max_length=100)
 state=models.CharField(max_length=100)
 address=models.TextField(blank=True)
 phone=models.CharField(max_length=30,blank=True)
 website=models.URLField(blank=True)
 def __str__(self):return self.name
class Review(models.Model):
 dealer=models.ForeignKey(Dealer,related_name='reviews',on_delete=models.CASCADE)
 user=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True)
 name=models.CharField(max_length=120)
 review=models.TextField()
 purchase=models.BooleanField(default=False)
 purchase_date=models.DateField(null=True,blank=True)
 sentiment=models.CharField(max_length=30,blank=True)
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self):return f'{self.dealer.name}: {self.name}'
class CarMake(models.Model):
 name=models.CharField(max_length=100,unique=True)
 def __str__(self):return self.name
class CarModel(models.Model):
 make=models.ForeignKey(CarMake,related_name='models',on_delete=models.CASCADE)
 name=models.CharField(max_length=100)
 year=models.PositiveIntegerField(default=2024)
 def __str__(self):return f'{self.make.name} {self.name}'
