from django.db import models

class adding(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    image =models.ImageField(upload_to='stock/',null=True,blank=True)

    def __str__(self):
        return self.name 
    
class crickets(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    image =models.ImageField(upload_to='stock/',null=True,blank=True)

    def __str__(self):
        return self.name
    
class foodballs(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    image =models.ImageField(upload_to='stock/',null=True,blank=True)

    def __str__(self):
        return self.name
    
class runnings(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    image =models.ImageField(upload_to='stock/',null=True,blank=True)

    def __str__(self):
        return self.name
    
class fashions(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    image =models.ImageField(upload_to='stock/',null=True,blank=True)

    def __str__(self):
        return self.name
    
class register(models.Model):
    username =models.CharField(max_length=100,unique=True)
    email =models.EmailField(unique=True)
    password =models.CharField(max_length=252)
    confirm_password =models.CharField(max_length=252)

    def __str__(self):
        return self.username





