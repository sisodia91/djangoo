from django.db import models



class Member(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    contact=models.CharField(max_length=10)
    join_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
# Create your models here.
