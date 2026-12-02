from django.db import models

class Employee(models.Model):
    employee_id = models.IntegerField(max_length=4)
    employee_name = models.CharField(max_length=50)
    employee_dept = models.CharField(max_length=50)
