from django.db import models

class Fighter(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    nickname = models.CharField(max_length=50, blank=True)
    p4p_rank = models.IntegerField()

    def __str__(self):
        return f"{self.first_name} '{self.nickname}' {self.last_name}"