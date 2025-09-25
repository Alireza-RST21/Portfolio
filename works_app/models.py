from django.db import models

# Create your models here.
class Work(models.Model):
    title=models.CharField(max_length=40,null=True)
    description =models.CharField(max_length=100,null=True)
    image = models.ImageField(null=True,blank=True,upload_to='images/')

    def __str__(self):
        return self.title