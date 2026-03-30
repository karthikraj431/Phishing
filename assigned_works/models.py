from django.db import models
from user.models import User
from consultant.models import Consultant
from temporary_user.models import TempUser
# Create your models here.




# class AssignedWorks(models.Model):
#     work_id = models.AutoField(primary_key=True)
#     # user_id = models.CharField(max_length=45, blank=True, null=True)
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     work = models.CharField(max_length=150)
#     description = models.CharField(max_length=50)
#     statuses = models.CharField(max_length=5000)
#     date = models.DateField(blank=True, null=True)
#     time = models.TimeField(blank=True, null=True)
#     # cons_id = models.IntegerField(blank=True, null=True)
#     cons = models.ForeignKey(Consultant, on_delete=models.CASCADE)
#     # temp_id = models.IntegerField(blank=True, null=True)
#     temp = models.ForeignKey(TempUser, on_delete=models.CASCADE)
#
#     class Meta:
#         managed = False
#         db_table = 'assigned_works'


class AssignedWorks(models.Model):
    work_id = models.AutoField(primary_key=True)
    # user_id = models.CharField(max_length=45, blank=True, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    work = models.CharField(max_length=150)
    description = models.CharField(max_length=50)
    statuses = models.CharField(max_length=5000)
    date = models.DateField(blank=True, null=True)
    time = models.TimeField(blank=True, null=True)
    # cons_id = models.IntegerField(blank=True, null=True)
    cons = models.ForeignKey(Consultant, on_delete=models.CASCADE)
    temp_id = models.CharField(max_length=50, blank=True, null=True)
    # temp = models.ForeignKey(TempUser, on_delete=models.CASCADE)

    class Meta:
        managed = False
        db_table = 'assigned_works'



