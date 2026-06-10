import uuid
from django.db import models
from django.contrib.auth.models import User

class Gym(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    is_active = models.BooleanField(default=True)
    member_count = models.PositiveIntegerField()
    added_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='gyms')

    def __str__(self):
        return self.name

class Coach(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    bio = models.TextField()
    gym = models.OneToOneField(Gym, on_delete=models.CASCADE, related_name='coach')
    added_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='coaches')

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Sponsor(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company_name = models.CharField(max_length=100)
    budget = models.PositiveIntegerField()
    contract_deadline = models.DateTimeField()
    gyms = models.ManyToManyField(Gym, related_name='sponsors')
    added_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sponsors_added')

    def __str__(self):
        return self.company_name