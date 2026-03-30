from django.db import models

# Create your models here.


class Consultant(models.Model):
    cons_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    phone_no = models.CharField(max_length=50)
    result = models.CharField(max_length=45)
    name = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    dob = models.DateField()
    photo = models.CharField(max_length=10000, blank=True, null=True)
    resume = models.CharField(max_length=1000000)

    class Meta:
        managed = False
        db_table = 'consultant'

