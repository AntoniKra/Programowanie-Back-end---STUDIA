from django.db import models

class Fighter(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    nickname = models.CharField(max_length=50, blank=True)
    p4p_rank = models.IntegerField()

    def __str__(self):
        return f"{self.first_name} '{self.nickname}' {self.last_name}"



class Organization(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=50)
    founded_year = models.IntegerField()
    president = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Event(models.Model):
    name = models.CharField(max_length=200)
    date = models.DateField()
    city = models.CharField(max_length=100)
    arena = models.CharField(max_length=100)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='events')

    def __str__(self):
        return f"{self.name} ({self.city})"