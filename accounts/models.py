from django.db import models
from django.contrib.auth.models import User

# Create your models here.
# Choise field dropedown option
USER_TYPE_CHOICES = (
    ('job_seeker', 'Job Seeker'),
    ('employer', 'Employer'),
)

class Profile(models.Model):
    # To extend User model of django
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # Type of User
    user_type = models.CharField(
        max_length=20,
        choices=USER_TYPE_CHOICES,
        default='job_seeker'
    )
    
    # Profile Image
    profile_image = models.ImageField(
        upload_to='profile_images/',
        blank=True,
        null=True,
    )
    
    # Resume Upload
    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True,
    )
    
    # Short Bio
    bio = models.TextField(blank=True)
    
    # To show readable name in admin panel
    def __str__(self):
        return self.user.username if self.user else "Orphan Profile"
