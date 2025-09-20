from django.db import models

# Create your models here.
class User(models.Model):
    uid=models.IntegerField(max_length=20)
    uname=models.CharField(max_length=200)
    uemail=models.EmailField()
    ucont=models.CharField(max_length=15)

    class Meta:
        db_table="user"