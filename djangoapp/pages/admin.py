from django.contrib import admin
from .models import Male, Female, Users, Products, Video, Username ,login

# Register your models here.
admin.site.register(Male)
admin.site.register(Female)
admin.site.register(Users)
admin.site.register(Products)
admin.site.register(Video)
admin.site.register(Username)
admin.site.register(login)

