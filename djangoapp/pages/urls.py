from django.urls import path,include
from . import views
urlpatterns = [
    # Add your URL patterns here
    # Example: path('', views.index, name='index'),
    path('index', views.index, name='index'),
    path('', views.about, name='about'),
    path('form', views.form, name='form'),
]