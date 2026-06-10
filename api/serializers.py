from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Gym, Coach, Sponsor

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['username', 'password', 'email']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user

class GymSerializer(serializers.ModelSerializer):
    added_by = serializers.ReadOnlyField(source='added_by.username')

    class Meta:
        model = Gym
        fields = ['id', 'name', 'address', 'is_active', 'member_count', 'added_by']

    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Nazwa klubu musi mieć co najmniej 3 znaki.")
        return value

class CoachSerializer(serializers.ModelSerializer):
    added_by = serializers.ReadOnlyField(source='added_by.username')

    class Meta:
        model = Coach
        fields = ['id', 'first_name', 'last_name', 'bio', 'gym', 'added_by']

class SponsorSerializer(serializers.ModelSerializer):
    added_by = serializers.ReadOnlyField(source='added_by.username')

    class Meta:
        model = Sponsor
        fields = ['id', 'company_name', 'budget', 'contract_deadline', 'gyms', 'added_by']