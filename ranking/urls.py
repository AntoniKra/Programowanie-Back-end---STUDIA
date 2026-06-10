from django.urls import path
from . import views

app_name = 'ranking'

urlpatterns = [
    path('', views.fighter_list, name='fighter_list'),
    path('organizacje/', views.organization_list, name='organization_list'),
    path('wydarzenia/', views.event_list, name='event_list'),
]