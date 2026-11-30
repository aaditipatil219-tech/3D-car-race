
from django.db import models


class RaceResult(models.Model):
    player_name = models.CharField(max_length=100, default="Player")
    position = models.PositiveIntegerField(default=1)
    laps_completed = models.PositiveIntegerField(default=0)
    race_time = models.FloatField(default=0)
    max_speed = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['position', 'race_time']

    def __str__(self):
        return f"{self.player_name} - Position {self.position}"
