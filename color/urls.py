from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('red/', views.red, name='red'),
    path('blue/', views.blue, name='blue'),
    path('green/', views.green, name='green'),
]
