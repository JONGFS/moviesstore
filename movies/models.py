from django.contrib.auth.models import User
from django.db import models
from django.conf import settings


class Movie(models.Model):
        id = models.AutoField(primary_key=True)
        name =models.CharField(max_length=255)
        price = models.IntegerField()
        description = models.TextField()
        image = models.ImageField(upload_to='movie_images/')
        def __str__(self):
            return str(self.id) + ' - ' + self.name

class Review(models.Model):
    id = models.AutoField(primary_key=True)
    comment = models.CharField(max_length=255)
    date = models.DateTimeField(auto_now_add=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    def __str__(self):
        return str(self.id) + ' - ' + self.movie.name


class MovieRequest(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="movie_requests",
    )
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            # optional: one request per user per movie name
            models.UniqueConstraint(fields=["user", "name"], name="uniq_user_movie_request")
        ]

    def __str__(self):
        return f"{self.name} - {self.user}"
# Create your models here.
