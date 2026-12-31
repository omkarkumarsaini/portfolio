from django.db import models


class Upload(models.Model):
    """A small image or PDF kept in the database, because Render's free disk is wiped."""
    file_data = models.BinaryField(blank=True, null=True)
    file_type = models.CharField(max_length=40, blank=True)

    class Meta:
        abstract = True


class Project(Upload):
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


class Certificate(Upload):
    title = models.CharField(max_length=120)
    issuer = models.CharField(max_length=120, blank=True)
    year = models.PositiveIntegerField(blank=True, null=True)
    link = models.URLField("Verification link", blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-year", "title"]

    def __str__(self):
        return self.title
