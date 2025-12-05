from django.db import models

# Create your models here.
from django.db import models

# Create your models here.
class Student(models.Model):
    Name = models.CharField(max_length=50)
    Email = models.EmailField()
    Contact = models.IntegerField()
    Details = models.CharField(max_length=50)
    def __str__(self):
        return self.Name+ " "+ self.Email + " "+ str(self.Contact)