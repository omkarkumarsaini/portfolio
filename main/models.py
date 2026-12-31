from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=100)
    tech = models.CharField(max_length=150)
    description = models.TextField()
    link = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class Skill(models.Model):
    category = models.CharField(max_length=60)
    items = models.CharField(max_length=250)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.category


class Message(models.Model):
    name = models.CharField(max_length=80)
    email = models.EmailField()
    text = models.TextField(max_length=2000)
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"
