from django.db import models

# Create your models here.
class Message(models.Model):
    message_id = models.AutoField(primary_key=True)
    sender_id = models.IntegerField()
    rec_id = models.IntegerField()
    status = models.CharField(max_length=45)
    message = models.CharField(max_length=450)

    class Meta:
        managed = False
        db_table = 'message'
