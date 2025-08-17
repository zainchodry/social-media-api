from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    email = models.EmailField(unique=True)



class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank = True, null = True)
    avatar = models.ImageField(upload_to="avatars/")
    websites = models.URLField(blank=True, null = True)


    def __str__(self):
        return self.user.username
    


    