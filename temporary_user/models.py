from django.db import models


# class TempUser(models.Model):
#     temp_id = models.CharField(primary_key=True, max_length=50)
#     email = models.CharField(max_length=100)
#
#     class Meta:
#         managed = False
#         db_table = 'temp_user'

class TempUser(models.Model):
    email = models.CharField(max_length=100)
    temp_id = models.AutoField(primary_key=True)

    class Meta:
        managed = False
        db_table = 'temp_user'


# Create your models here.
