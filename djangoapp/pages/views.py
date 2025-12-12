from django.shortcuts import render
from django.http import HttpResponse
from .models import login
from .forms import loginForm




def index(request):
    x={'name':'ilyas'
       ,'age':'194919191845'}
    return render(request, 'index.html',x)

def about(request):
    return render(request, 'about.html')


def form(request):
   if request.method=='POST':

    x=request.POST.get('username')
    y=request.POST.get('password')
    
    data=login(username=x,password=y) 
    data.save()
  


   return render(request, 'form.html',{'lf':loginForm}) 

