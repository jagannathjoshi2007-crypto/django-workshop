from django.db import models

class Student(models.Model):
    name    = models.CharField(max_length=30)
    mobile  = models.CharField()
    email   = models.EmailField()
    address = models.CharField()