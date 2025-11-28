from django.db import models

# Create your models here.
class Register(models.Model):
    user_name = models.CharField(max_length=100,unique=True)
    email = models.EmailField()
    password = models.CharField(max_length=50)

class Events(models.Model):
    user = models.ForeignKey(Register,on_delete=models.CASCADE,null=True)
    event_name = models.CharField(max_length=50)
    event_date = models.DateField()
    event_time = models.TimeField()
    event_location = models.CharField(max_length=225)

    def __str__(self):
        return self.event_name
