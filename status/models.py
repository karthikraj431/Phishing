from django.db import models
from consultant.models import Consultant
from assigned_works.models import AssignedWorks
# Create your models here.


class Status(models.Model):
    status_id = models.AutoField(primary_key=True)
    # cons_id = models.IntegerField()
    cons = models.ForeignKey(Consultant,on_delete=models.CASCADE)
    # work_id = models.IntegerField()
    work = models.ForeignKey(AssignedWorks,on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=500)

    class Meta:
        managed = False
        db_table = 'status'
