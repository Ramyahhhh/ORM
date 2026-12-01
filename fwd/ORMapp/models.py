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
