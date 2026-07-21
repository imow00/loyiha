from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('category/<str:cat_name>/', views.category_view, name='category'),
    path('interaction/<int:movie_id>/<str:action>/', views.toggle_interaction, name='toggle_interaction'),
    path('favorites/', views.favorites_view, name='favorites'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
]