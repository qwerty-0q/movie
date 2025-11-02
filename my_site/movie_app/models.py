from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


STATUS_CHOICES = (
        ('pro','pro'),
        ('simple','simple')
)

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(15),
                                                       (MaxValueValidator(70))], null=True, blank=True)
    phone_number = PhoneNumberField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='simple')

    def __str__(self):
        return f'{self.first_name}-{self.last_name}'

class Country(models.Model):
    country_name = models.CharField(max_length=64,unique=True)

    def __str__(self):
        return self.country_name

class Director(models.Model):
    director_name = models.CharField(max_length=64)
    bio = models.TextField()
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)],null=True, blank=True)

    def __str__(self):
        return f'{self.director_name}'

class Actor(models.Model):
    actor_name = models.CharField(max_length=54)
    bio = models.TextField()
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], null=True, blank=True)
    actor_image = models.ImageField(upload_to='actor_image/', null=True,blank=True)

    def __str__(self):
        return f'{self.actor_name}'

class Genre(models.Model):
    gere_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.gere_name

class Movie(models.Model):
    movie_name = models.CharField(max_length=64)
    year = models.DateTimeField()
    country = models.DateTimeField(Country)
    director = models.ManyToManyField(Director)
    actor = models.ManyToManyField(Actor)
    genre = models.ManyToManyField(Genre)
    TYPES_CHOICES = (
        ('144p','144p'),
        ('360p','360p'),
        ('480p','480p'),
        ('720p','720p'),
        ('1080p','1080p'),
)
    types = models.CharField(max_length=6, choices=TYPES_CHOICES, default='360p')
    movie_time = models.PositiveSmallIntegerField()
    description = models.TextField()
    movie_trailer = models.FileField(upload_to='movie_trailer/')
    movie_image = models.ImageField(upload_to='movie_photo/')
    status_movie = models.CharField(max_length=20, choices=STATUS_CHOICES, default='simple')

    def __str__(self):
        return f' {self.movie_name}{self.status_movie}'


class MovieLanguages(models.Model):
    language = models.CharField(max_length=32)
    video = models.FileField(upload_to='movie_video/')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)


    def str(self):
        return self.language

class Moments(models.Model):
        movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
        movie_moments = models.ImageField(upload_to='movie_moments/')


class Rating(models.Model):
        user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
        movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
        stars = models.CharField(max_length=20, choices=[(i, str(i)) for i in range(1, 11)], null=True, blank=True)
        text = models.TextField(null=True, blank=True)
        created_date = models.DateTimeField(auto_now_add=True)


class Favorite(models.Model):
        user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)


class FavoriteMovie(models.Model):
        cart = models.ForeignKey(Favorite,on_delete=models.CASCADE)
        movie = models.ForeignKey(Movie, on_delete=models.CASCADE)


class History(models.Model):
        user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
        movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
        viewed_at = models.DateTimeField(auto_now_add=True)







