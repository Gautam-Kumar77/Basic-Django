from django.db import models

# Create your models here.

class Employee(models.Model):
    First_name = models.CharField(max_length=50)
    Last_name = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='images')
    Designation = models.CharField(max_length=50)
    Email = models.EmailField(max_length=50, unique=True)
    Phone_Number = models.CharField(max_length=12, blank=True)
    Created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)
  
    def __str__(self):
     return self.First_name