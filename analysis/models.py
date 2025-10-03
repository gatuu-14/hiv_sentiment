from django.db import models
from django.utils import timezone


class SentimentRecord(models.Model):
    text = models.TextField()
    prediction = models.CharField(max_length=10, choices=[
        ("positive", "Positive"),
        ("negative", "Negative"),
        ("neutral", "Neutral"),
    ])
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.text[:30]}... → {self.prediction}"


class DatasetEntry(models.Model):
    """Store raw dataset entries for training/testing"""
    content = models.TextField()
    label = models.CharField(max_length=10, choices=[
        ("positive", "Positive"),
        ("negative", "Negative"),
        ("neutral", "Neutral"),
    ])

    def __str__(self):
        return f"{self.label}: {self.content[:25]}..."


class Feedback(models.Model):
    """Allow end users to give feedback on HIV/AIDS awareness"""
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    message = models.TextField()
    submitted_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Feedback from {self.name}"


