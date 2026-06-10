from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

app_name = 'api'

urlpatterns = [
    # Uwierzytelnianie i Rejestracja
    path('auth/register/', views.UserRegistrationView.as_view(), name='auth_register'),
    path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Gym endpoints
    path('gyms/', views.GymListView.as_view(), name='gym_list'),
    path('gyms/create/', views.GymCreateView.as_view(), name='gym_create'),
    path('gyms/<uuid:pk>/', views.GymDetailView.as_view(), name='gym_detail'),
    path('gyms/<uuid:pk>/update/', views.GymUpdateView.as_view(), name='gym_update'),
    path('gyms/<uuid:pk>/delete/', views.GymDeleteView.as_view(), name='gym_delete'),

    # Coach endpoints
    path('coaches/', views.CoachListView.as_view(), name='coach_list'),
    path('coaches/create/', views.CoachCreateView.as_view(), name='coach_create'),
    path('coaches/<uuid:pk>/', views.CoachDetailView.as_view(), name='coach_detail'),
    path('coaches/<uuid:pk>/update/', views.CoachUpdateView.as_view(), name='coach_update'),
    path('coaches/<uuid:pk>/delete/', views.CoachDeleteView.as_view(), name='coach_delete'),

    # Sponsor endpoints
    path('sponsors/', views.SponsorListView.as_view(), name='sponsor_list'),
    path('sponsors/create/', views.SponsorCreateView.as_view(), name='sponsor_create'),
    path('sponsors/<uuid:pk>/update/', views.SponsorUpdateView.as_view(), name='sponsor_update'),
    path('sponsors/<uuid:pk>/delete/', views.SponsorDeleteView.as_view(), name='sponsor_delete'),
    
    # Widok funkcyjny (Zadanie 9)
    path('sponsors/functional/<uuid:pk>/', views.sponsor_detail_functional, name='sponsor_detail_functional'),
]