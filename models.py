from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    profile_picture = models.ImageField(
        upload_to="profile_pictures/",
        default="default.png"
    )

    followers = models.ManyToManyField(
        User,
        related_name="following",
        blank=True
    )

    def __str__(self):
        return self.user.username