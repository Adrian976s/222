from django.db import models

# Create your models here.
class Subject(models.Model):
    username = models.CharField(max_length = 150,uneque= True)
    email = models.EmailField(uneque =True)
    role = models.CharField(max_length=20,default="user")
    
    def __str__(self):
        return self.username
        