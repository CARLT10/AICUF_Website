# Create your models here.
# models.py
from django.db import models

class MoodFeedback(models.Model):
    MOOD_CHOICES = [
        ('happy', '😃 Happy'),
        ('neutral', '😐 Neutral'),
        ('sad', '😞 Sad'),
    ]

    mood = models.CharField(max_length=10, choices=MOOD_CHOICES)
    comment = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.mood} at {self.submitted_at}"


