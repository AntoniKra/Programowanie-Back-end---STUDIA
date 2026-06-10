from django.urls import path
from . import views

app_name = 'ranking'

urlpatterns = [
    path('', views.fighter_list, name='fighter_list'),
]