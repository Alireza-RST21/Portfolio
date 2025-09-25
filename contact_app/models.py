from django.db import models

# Create your models here.
class Contact(models.Model):
    email=models.CharField(max_length=50,blank=True,null=True)
    phone=models.CharField(max_length=50,blank=True,null=True)
    location=models.CharField(max_length=50,blank=True,null=True)

class Form(models.Model):
    name =models.CharField(max_length=30)
    email =models.EmailField()
    sub =models.CharField(max_length=100)
    body = models.TextField()
    
    def __str__(self):
        return self.name and self.email