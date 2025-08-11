from django.urls import path
from . import views

urlpatterns = [
    path('', views.public_feed, name='feed'),
    path('login/', views.login, name='login'),
    path('add/', views.add_post),
    path('get_token/', views.get_token),
]