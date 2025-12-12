from django.shortcuts import render
from django.http import HttpResponse
from .models import products as ProductModel  # Give it an alias

# Create your views here.
def product(request):
    return render(request,'products/product.html') 




def products(request):
   pro = ProductModel.objects.all()  # Changed this line!
   return render(request, 'products/products.html', {'pro': pro.filter(price__range={10,500})}) 



