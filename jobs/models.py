from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Category(models.Model):
    name= models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.name or "Unnamed Category"
    
class Job(models.Model):
    title = models.CharField(max_length=200)
    company_name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    salary = models.CharField(max_length=200)
    description = models.TextField()
    
    STATUS_CHOICES = (
        ('open', 'Open'),
        ('closed', 'Closed'),
    )
    
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='open',
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='jobs',
        
    )
    posted_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='jobs'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title or "Unnamed Job"
    

class JobApplication(models.Model):
    class Meta:
        unique_together = ('job', 'applicant')
    
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('shortlisted', 'Shortlisted'),
        ('rejected', 'Rejected'),
    )
    
    job = models.ForeignKey(
        Job, 
        on_delete=models.CASCADE,
        related_name='applications'
    )
    
    applicant = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    
    applied_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        applicant = self.applicant.username if self.applicant_id else "Unknown User"
        job = self.job.title if self.job_id else "Unknown Job"
        return f"{applicant} applied to {job}"
    
class SavedJob(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='saved_jobs'
    )
    
    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name='saved_by',
    )
    
    saved_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('user', 'job')
        
    def __str__(self):
        user = self.user.username if self.user_id else "Unknown User"
        job = self.job.title if self.job_id else "Unknown Job"
        return f"{user} saved {job}"

