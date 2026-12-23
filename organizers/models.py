from django.db import models


class Organizer(models.Model):

    name = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    email = models.EmailField(blank=True)

    phone = models.CharField(max_length=20, blank=True)

    logo = models.ImageField(
        upload_to='organizers/',
        blank=True,
        null=True
    )

    website = models.URLField(blank=True)

    def __str__(self):
        return self.name