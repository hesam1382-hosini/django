from django.urls import path
from . import views

urlpatterns = [
    path('cat/', views.cat, name='cat'),
    path('dog/', views.dog, name='dog'),
    path('eagle/', views.eagle, name='eagle'),
]
