from django.db import models

# Create your models here.
class Female(models.Model):
    name_female=models.CharField(max_length=50,null=True)
    def __str__(self):
        return self.name_female

class Male(models.Model):
    name_male=models.CharField(max_length=50,null=True)
    Girls=models.OneToOneField(Female,on_delete=models.CASCADE)
    def __str__(self):
         return self.name_male
    



class Products(models.Model):
    product_name=models.CharField(max_length=50,null=True)
    product_price=models.IntegerField(null=True)
    def __str__(self):
        return self.product_name         
    
class Users(models.Model):
     username=models.CharField(max_length=50,null=True)
    # password=models.CharField(max_length=50,null=True)
     products=models.ForeignKey(Products,on_delete=models.CASCADE)
     def __str__(self):
        return self.username 
    


class Video(models.Model):
    title=models.CharField(max_length=50,null=True)
   
    def __str__(self):
        return self.title        
    
class Username(models.Model):
      name=models.CharField(max_length=50,null=True)
       
      watch=models.ManyToManyField(Video)
      def __str__(self):
        return self.name 


class login(models.Model):
    username=models.CharField(max_length=50)
    password=models.CharField(max_length=50)
    def __str__(self):
        return self.username 
    