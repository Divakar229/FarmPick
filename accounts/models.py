from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class User(AbstractUser):
    class Role(models.TextChoices):
        OWNER ='owner','Farm owner'
        VISITOR = 'visitor','Visitor'

    role=models.CharField(max_length=10,choices=Role.choices,default=Role.VISITOR)
    phone = models.CharField(max_length=10,blank=True)

