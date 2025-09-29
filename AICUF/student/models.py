from django.db import models
import datetime
import os
from django.utils import timezone
from django.contrib.auth.hashers import make_password

# model for student_studentregistration
class StudentRegistration(models.Model):
    register_number = models.CharField(max_length=20, primary_key=True, unique=True)
    password = models.CharField(max_length=128)  # Will store hashed passwords
    
    def save(self, *args, **kwargs):
        if not self.password.startswith('pbkdf2_'):  # Avoid double hashing
            self.password = make_password(self.password)
        super().save(*args, **kwargs)
    def __str__(self):
        return self.register_number

# model for student_application
def student_profile_path(instance, filename):
    """Stores profile pictures using register_number."""
    ext = filename.split('.')[-1]  # Get file extension
    filename = f"{instance.register_number}_profile.{ext}"
    return os.path.join("profile_pictures", filename)

def declaration_form_path(instance, filename):
    """Stores declaration forms using register_number."""
    ext = filename.split('.')[-1]
    filename = f"{instance.register_number}_declaration.{ext}"
    return os.path.join("declaration_forms", filename)

class StudentApplication(models.Model):
    register_number = models.OneToOneField(
        "StudentRegistration", 
        on_delete=models.CASCADE, 
        primary_key=True
    )
    fullName = models.CharField(max_length=100, default="Unknown")
    phoneNumber = models.CharField(max_length=15, default="0000000000")
    email = models.EmailField(unique=True, default="unknown@example.com")
    date_of_birth = models.DateField(default=datetime.date(2000, 1, 1))
    course = models.CharField(max_length=50, default="Not Specified")
    department = models.CharField(max_length=50, default="Not Specified")
    address = models.TextField(default="No Address Provided")
    shifts = models.CharField(max_length=10, default="Morning")

    # Store profile picture using MEDIA storage
    profile_picture = models.ImageField(
        upload_to=student_profile_path, null=True, blank=True
    )

    # Store declaration form using MEDIA storage
    declaration_form = models.FileField(
        upload_to=declaration_form_path, null=True, blank=True
    )

    def __str__(self):
        return f"{self.fullName} ({self.register_number})"
    


class ClaimAttendance(models.Model):
    register_number = models.ForeignKey(StudentRegistration, on_delete=models.CASCADE)
    event_name = models.CharField(max_length=100)
    from_date = models.DateField()
    to_date = models.DateField()
    sessions_missed = models.CharField(max_length=100)  # Comma-separated values
    description = models.TextField()
    status = models.CharField(max_length=20, default='Not Approved')

    def __str__(self):
        return f"{self.register_number} - {self.event_name}"



# model for token


class PasswordResetToken(models.Model):
    student = models.ForeignKey(StudentRegistration, on_delete=models.CASCADE)
    token = models.CharField(max_length=64, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def is_valid(self):
        return timezone.now() - self.created_at < timezone.timedelta(hours=1)