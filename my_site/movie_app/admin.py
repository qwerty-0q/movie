from django.contrib import admin
from .models import (UserProfile, Country, Director,Actor, Genre, Movie,
                     MovieLanguages, Moments, Rating, FavoriteMovie, History)

admin.site.register(UserProfile)