from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Movie, Comment
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.db.models import Q

# Bosh sahifa va Kategoriyalar
def home(request):
    q = request.GET.get('q', '')
    if q:
        movies = Movie.objects.filter(Q(title__icontains=q) | Q(description__icontains=q)).distinct().order_by('-id')
    else:
        movies = Movie.objects.all().order_by('-id')
    return render(request, 'index.html', {'movies': movies, 'query': q})

def category_view(request, cat_name):
    movies = Movie.objects.filter(category__icontains=cat_name).order_by('-id')
    return render(request, 'index.html', {'movies': movies, 'category_name': cat_name})

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    # Ko'rishlar sonini oshiramiz
    movie.views_count += 1
    movie.save(update_fields=['views_count'])
    
    similar_movies = Movie.objects.filter(genres__in=movie.genres.all()).exclude(id=movie.id).distinct()[:6]
    
    if request.method == 'POST':
        name = request.POST.get('name')
        text = request.POST.get('text')
        if name and text:
            Comment.objects.create(movie=movie, name=name, text=text)
            return redirect('movie_detail', movie_id=movie.id)
            
    return render(request, 'detail.html', {
        'movie': movie,
        'similar_movies': similar_movies
    })

# AUTHENTICATION: LOGIN, LOGOUT, REGISTER

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Username yoki parol xato!")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Ro'yxatdan o'tishda xatolik! Ma'lumotlarni tekshiring.")
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

# INTERACTION (Likes, Saves)
def toggle_interaction(request, movie_id, action):
    if not request.user.is_authenticated:
        return JsonResponse({'status': 'login_required'})
    
    movie = get_object_or_404(Movie, id=movie_id)
    if action == 'like':
        if request.user in movie.likes.all():
            movie.likes.remove(request.user)
            active = False
        else:
            movie.likes.add(request.user)
            active = True
        return JsonResponse({'status': 'success', 'active': active, 'count': movie.likes.count()})
    elif action == 'save':
        if request.user in movie.saves.all():
            movie.saves.remove(request.user)
            active = False
        else:
            movie.saves.add(request.user)
            active = True
        return JsonResponse({'status': 'success', 'active': active})
    return JsonResponse({'status': 'error'})

@login_required
def favorites_view(request):
    movies = request.user.saved_movies.all() # related_name 'saved_movies' ni ishlating
    return render(request, 'favorites.html', {'movies': movies})