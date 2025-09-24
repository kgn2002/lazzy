from django.db import models
# Create your models here.


class Student(models.Model):
    roll=models.IntegerField(primary_key=True)
    student_name=models.CharField(max_length=100)
    course=models.CharField(max_length=100)

    def __str__(self):
        return f"{self.roll}-{self.student_name}-{self.course}"

    class Meta:
        db_table='student'