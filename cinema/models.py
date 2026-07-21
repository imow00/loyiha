from django.db import models
from django.utils.text import slugify 
from django.contrib.auth.models import User # MUXIM: User ni import qildik

class Genre(models.Model):
    name = models.CharField(max_length=50, verbose_name="Janr nomi")
    def __str__(self): return self.name

class Actor(models.Model):
    name = models.CharField(max_length=100, verbose_name="Aktyor nomi")
    image = models.ImageField(upload_to='actors/', verbose_name="Aktyor rasmi")
    def __str__(self): return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200, verbose_name="Kino nomi")
    slug = models.SlugField(unique=True, blank=True, verbose_name="URL manzili")
    poster = models.ImageField(upload_to='posters/', verbose_name="Kino rasmi")
    background = models.ImageField(upload_to='backgrounds/', verbose_name="Orqa fon rasmi", blank=True, null=True)
    
    year = models.IntegerField(verbose_name="Yili")
    country = models.CharField(max_length=100, verbose_name="Davlati", default="Xorij")
    category = models.CharField(max_length=50, verbose_name="Bo'limi")
    genres = models.ManyToManyField(Genre, verbose_name="Janrlar")
    rating = models.CharField(max_length=10, default="+0", verbose_name="Reyting")
    
    description = models.TextField(verbose_name="Kino tavsifi", blank=True, null=True)
    director = models.CharField(max_length=100, verbose_name="Rejissyor", blank=True, null=True)
    actors = models.ManyToManyField(Actor, verbose_name="Aktyorlar", blank=True)

    video_480 = models.FileField(upload_to='movies/480p/', blank=True, null=True, verbose_name="Video 480p")
    video_720 = models.FileField(upload_to='movies/720p/', blank=True, null=True, verbose_name="Video 720p")
    video_1080 = models.FileField(upload_to='movies/1080p/', blank=True, null=True, verbose_name="Video 1080p")
    
    watch_url = models.URLField(blank=True, null=True, verbose_name="Onlayn ko'rish linki")
    download_url = models.URLField(blank=True, null=True, verbose_name="Yuklab olish linki")
    
    # Likes va Saves uchun User ni ishlatamiz
    likes = models.ManyToManyField(User, related_name='liked_movies', blank=True)
    saves = models.ManyToManyField(User, related_name='saved_movies', blank=True)
    
    dislikes = models.PositiveIntegerField(default=0, verbose_name="Dislike")
    views_count = models.PositiveIntegerField(default=0, verbose_name="Ko'rishlar soni")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Qo'shilgan sana")
    
    quality_1080 = models.BooleanField(default=False, verbose_name="1080p")
    quality_720 = models.BooleanField(default=False, verbose_name="720p")
    quality_480 = models.BooleanField(default=False, verbose_name="480p")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super(Movie, self).save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Kino"
        verbose_name_plural = "Kinolar"




class Screenshot(models.Model):
    movie = models.ForeignKey(Movie, related_name='screenshots', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='screenshots/')

    def __str__(self):
        return f"Skrinshot: {self.movie.title}"
    

class Comment(models.Model):
    movie = models.ForeignKey(Movie, related_name='comments', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.movie.title}"