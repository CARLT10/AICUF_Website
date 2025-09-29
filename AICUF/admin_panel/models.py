from django.db import models

# Create your models here.
# model for announcement
class Announcement(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    

# model for event management
class Event(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    photo = models.ImageField(upload_to='event_photos/')

    def __str__(self):
        return self.title
    

# model for council member management
class CouncilMember(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='council_photos/')

    def __str__(self):
        return f"{self.role} - {self.name}"
    
# model for coordinators management
class Coordinator(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='coordinator_photos/')

    def __str__(self):
        return f"{self.name} - {self.role}"
    

# model for team contact management
class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='team_photos/')
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return self.name
