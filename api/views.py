from django.shortcuts import render

# Create your views here.
from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Gym, Coach, Sponsor
from .serializers import UserRegistrationSerializer, GymSerializer, CoachSerializer, SponsorSerializer
from .permissions import IsOwnerOrAdminOrReadOnly

# --- REJESTRACJA (Zadanie 8) ---
class UserRegistrationView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]

# --- WIDOKI KLASOWE DLA GYM (5 klasowych) ---
class GymListView(generics.ListAPIView):
    queryset = Gym.objects.all()
    serializer_class = GymSerializer
    permission_classes = [permissions.AllowAny]

class GymCreateView(generics.CreateAPIView):
    queryset = Gym.objects.all()
    serializer_class = GymSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(added_by=self.request.user)

class GymDetailView(generics.RetrieveAPIView):
    queryset = Gym.objects.all()
    serializer_class = GymSerializer
    permission_classes = [permissions.AllowAny]

class GymUpdateView(generics.UpdateAPIView):
    queryset = Gym.objects.all()
    serializer_class = GymSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdminOrReadOnly]

class GymDeleteView(generics.DestroyAPIView):
    queryset = Gym.objects.all()
    serializer_class = GymSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdminOrReadOnly]


# --- WIDOKI KLASOWE DLA COACH (5 klasowych) ---
class CoachListView(generics.ListAPIView):
    queryset = Coach.objects.all()
    serializer_class = CoachSerializer
    permission_classes = [permissions.AllowAny]

class CoachCreateView(generics.CreateAPIView):
    queryset = Coach.objects.all()
    serializer_class = CoachSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(added_by=self.request.user)

class CoachDetailView(generics.RetrieveAPIView):
    queryset = Coach.objects.all()
    serializer_class = CoachSerializer
    permission_classes = [permissions.AllowAny]

class CoachUpdateView(generics.UpdateAPIView):
    queryset = Coach.objects.all()
    serializer_class = CoachSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdminOrReadOnly]

class CoachDeleteView(generics.DestroyAPIView):
    queryset = Coach.objects.all()
    serializer_class = CoachSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdminOrReadOnly]


# --- WIDOKI KLASOWE DLA SPONSOR (4 klasowe) ---
class SponsorListView(generics.ListAPIView):
    queryset = Sponsor.objects.all()
    serializer_class = SponsorSerializer
    permission_classes = [permissions.AllowAny]

class SponsorCreateView(generics.CreateAPIView):
    queryset = Sponsor.objects.all()
    serializer_class = SponsorSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(added_by=self.request.user)

class SponsorUpdateView(generics.UpdateAPIView):
    queryset = Sponsor.objects.all()
    serializer_class = SponsorSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdminOrReadOnly]

class SponsorDeleteView(generics.DestroyAPIView):
    queryset = Sponsor.objects.all()
    serializer_class = SponsorSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdminOrReadOnly]


# --- WIDOK FUNKCYJNY DLA SPONSOR (1 funkcyjny obsługujący GET, PUT, PATCH, DELETE) ---
@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def sponsor_detail_functional(request, pk):
    try:
        sponsor = Sponsor.objects.get(pk=pk)
    except Sponsor.DoesNotExist:
        return Response({"detail": "Nie znaleziono."}, status=status.HTTP_404_NOT_FOUND)

    # Sprawdzenie uprawnień obiektowych dla metod modyfikujących
    if request.method in ['PUT', 'PATCH', 'DELETE']:
        if not request.user.is_authenticated:
            return Response({"detail": "Brak uwierzytelnienia."}, status=status.HTTP_401_UNAUTHORIZED)
        if sponsor.added_by != request.user and not request.user.is_staff:
            return Response({"detail": "Brak uprawnień do modyfikacji tego obiektu."}, status=status.HTTP_403_FORBIDDEN)

    if request.method == 'GET':
        serializer = SponsorSerializer(sponsor)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = SponsorSerializer(sponsor, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'PATCH':
        serializer = SponsorSerializer(sponsor, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        sponsor.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)