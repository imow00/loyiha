from django.contrib import admin
from .models import Movie, Genre, Actor, Screenshot, Comment

class ScreenshotInline(admin.TabularInline):
    model = Screenshot
    extra = 3

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'year', 'category', 'rating', 'views_count')
    search_fields = ('title', 'director')
    inlines = [ScreenshotInline]
    
    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('title', 'poster', 'background', 'year', 'country', 'category', 'genres', 'rating')
        }),
        ('Kino tavsifi', {
            'fields': ('description', 'director', 'actors')
        }),
        ('Video va Sifat', {
            'fields': ('video_480', 'video_720', 'video_1080', 'watch_url', 'download_url', 'quality_1080', 'quality_720', 'quality_480')
        }),
        ('Statistika', {
            'fields': ('likes', 'dislikes', 'views_count')
        }),
    )

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Actor)
class ActorAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'movie', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'text', 'movie__title')