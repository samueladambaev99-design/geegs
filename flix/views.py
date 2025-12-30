from django.shortcuts import render
from .models import Movie, Settings

def index(request):
    movies = Movie.objects.all()
    settings = Settings.objects.first()

    return render(request, 'flix/index.html', {
        'movies': movies,
        'settings': settings
    })
