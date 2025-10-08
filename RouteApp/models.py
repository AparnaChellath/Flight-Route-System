from django.db import models

# Create your models here.
class AirportRoute(models.Model):
    airport_code=models.CharField(max_length=100)
    position=models.IntegerField()
    duration=models.IntegerField()

    def __str__(self):
        return self.airport_code