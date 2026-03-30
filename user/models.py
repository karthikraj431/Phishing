from django.db import models

# Create your models here.


class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    name = models.CharField(max_length=50)
    dob = models.DateField()
    phone_no = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    result = models.CharField(max_length=45)
    photo = models.CharField(max_length=1000)

    class Meta:
        managed = False
        db_table = 'user'

