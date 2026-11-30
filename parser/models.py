from django.db import models

class ReadModel(models.Model):
    title = models.CharField(max_length=700)
    author = models.CharField(max_length=300)
    genre = models.CharField(max_length=300)
    image = models.URLField()
    url = models.URLField()

    def __str__(self):
        return self.title