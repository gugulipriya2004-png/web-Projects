from django.urls import path
from .views import *
urlpatterns = [
    path('',login,name='login'),      
    path('register/',register,name='register'),
    path('profile/',profile,name='profile'),
    path('logout/',logout,name='logout'),
    path('update/',update,name='update')
]