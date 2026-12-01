# Ex02 Django ORM Web Application
## Date: 1-12-26
## Name: RAMYA M
## REG NO: 26017329


## AIM
To develop a Django Application to store and retrieve data from a E-Commerce Website Database for Amazon or Flipkart using Object Relational Mapping(ORM).


## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM
~~~
admins.py
from django.contrib import admin
from .models import zomato,zomatoAdmin
admin.site.register(zomato,zomatoAdmin)

models.py
from django.db import models
from django.contrib import admin
class zomato(models.Model):
    rid=models.IntegerField()
    rname=models.CharField(max_length=100)
    cusine=models.CharField()
    location=models.CharField()
    rating=models.FloatField()

class zomatoAdmin(admin.ModelAdmin):
    list_display=('rid','rname','cusine','location','rating')

~~~




## OUTPUT
![alt text](<../Screenshot 2026-12-01 154208.png>)
Include the screenshot of your admin page.


## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully
