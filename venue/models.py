from django.db import models


class Venue(models.Model):

    name = models.CharField(max_length=200)

    address = models.CharField(max_length=255, blank=True)

    city = models.CharField(max_length=100, blank=True)

    description = models.TextField(blank=True)

    map_url = models.URLField(blank=True)

    image = models.ImageField(
        upload_to='venues/',
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.name}, {self.city}"