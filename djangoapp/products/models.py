from django.db import models
from datetime import datetime
# Create your models here.
class products(models.Model):
    x=[
      ('Electronics','Electronics'),
      ('Clothing','Clothing'),

    ]
    name=models.CharField(max_length=100,default='')
    content=models.TextField(null=True,blank=True)
    price=models.DecimalField(max_digits=5,decimal_places=2)
    image=models.ImageField(upload_to='photos/%y/%m/%d',default='photos/25/11/09/1.png')
    actiPe=models.BooleanField(default=True)
    category=models.CharField(max_length=100,null=True,blank=True ,choices=x)  

    def __str__(self):
       return self.name
    class Meta:
        verbose_name='product'
        ordering=['name']


class Test(models.Model):
    date=models.DateField()
    time=models.TimeField(null=True,blank=True)
    created=models.DateTimeField(default=datetime.now)
   