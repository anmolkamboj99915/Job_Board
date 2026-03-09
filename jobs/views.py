from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Job, JobApplication, Category, SavedJob
from .forms import JobCreateForm
from django.db import models
from django.core.paginator import Paginator
from django.core.mail import send_mail
from django.conf import settings
from django.db.models import Count
import json
from accounts.models import Profile

# Create your views here.
# Job List views
def job_list(request):
    query = request.GET.get('q', '').strip()
    jobs = Job.objects.filter(status='open').order_by('-created_at')
    
    category_id = request.GET.get('category')
    if category_id and category_id.isdigit():
        jobs = jobs.filter(category_id=int(category_id))
        
    if query:
        jobs = jobs.filter(
            models.Q(title__icontains=query) |
            models.Q(company_name__icontains=query) |
            models.Q(location__icontains=query)
        )
        
    paginator = Paginator(jobs, 10)
    page_number = request.GET.get('page', '1')
    if not str(page_number).isdigit():
        page_number = '1'
        
    page_obj = paginator.get_page(page_number)
    categories = Category.objects.all()
    
    return render(request, 'jobs/job_list.html', {
        'page_obj': page_obj,
        'jobs': page_obj.object_list,
        'categories': categories,
    })

# Job Detail View
def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, 'jobs/job_detail.html', {'job': job})

# Create Job View (Only Employer)
@login_required
def create_job(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if profile.user_type != 'employer':
        messages.error(request, "Only employers can post jobs.")
        return redirect('job-list')
    
    if request.method == 'POST':
        form = JobCreateForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.posted_by = request.user
            job.save()
            messages.success(request, "Job posted successfully")
            return redirect('job-list')
    else:
        form = JobCreateForm()
        
    return render(request, 'jobs/create_job.html', {'form': form})
    
# Apply Job View
@login_required
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk, status='open')
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if profile.user_type != 'job_seeker':
        messages.error(request, "Only job seekers can apply.")
        return redirect('job-detail', pk=pk)
    
    application, created = JobApplication.objects.get_or_create(
            job = job,
            applicant = request.user
        )
    if not created:
        messages.warning(request, "You have already applied for this job")
        return redirect('job-detail', pk=pk)
            
    # Send Email to Employer
    if job.posted_by.email:  
        try: 
            send_mail(
                subject=f"New Application for {job.title}",
                message=f"{request.user.username} has applied for your job: {job.title}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[job.posted_by.email],
                fail_silently=True,
            )
        except Exception:
            pass
    messages.success(request, "Application submitted successfully!")
    return redirect('job-detail', pk=pk)

@login_required
def applied_jobs(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if profile.user_type != 'job_seeker':
        messages.error(request, "Only job seekers can view applied jobs.")
        return redirect('job-list')
    
    applications = JobApplication.objects.filter(
        applicant=request.user
    ).order_by('-applied_at')
    
    return render(request, 'jobs/applied_jobs.html', {
        'applications': applications
    })

@login_required
def employer_dashboard(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if profile.user_type != 'employer':
        messages.error(request, "Only employers can access dashboard")
        return redirect('job-list')
    
    jobs = Job.objects.filter(
        posted_by=request.user
    ).annotate(
        application_count=Count('applications')
    ).prefetch_related(
        'applications__applicant'
    )
    
    total_jobs = jobs.count()
    open_jobs = jobs.filter(status='open').count()
    closed_jobs = jobs.filter(status='closed').count()
    total_applications = JobApplication.objects.filter(
        job__posted_by=request.user
    ).count()
    
    job_labels = [job.title or "Untitled Job" for job in jobs]
    application_counts = [job.application_count for job in jobs]
    
    return render(request, 'jobs/employer_dashboard.html', {
        'jobs': jobs,
        'total_jobs': total_jobs,
        'open_jobs': open_jobs,
        'closed_jobs': closed_jobs,
        'total_applications': total_applications,
        'application_counts': json.dumps(application_counts),
        'job_labels': json.dumps(job_labels),
    })
    
@login_required
def edit_job(request, pk):
    job = get_object_or_404(Job, pk=pk, posted_by=request.user)
    
    if request.method == "POST":
        form = JobCreateForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, "Job updated successfully!")
            return redirect('employer-dashboard')
    else:
        form = JobCreateForm(instance=job)
            
    return render(request, 'jobs/edit_job.html', {'form': form})
    
@login_required
def delete_job(request, pk):
    job = get_object_or_404(Job, pk=pk, posted_by=request.user)
    
    if request.method == 'POST':
        job.delete()
        messages.success(request, "Job deleted successfully!")
        return redirect('employer-dashboard')
    
    return render(request, 'jobs/delete_job.html', {'job': job})

@login_required
def toggle_save_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if profile.user_type != 'job_seeker':
        messages.error(request, "Only job seekers can save jobs.")
        return redirect('job-detail', pk=pk)
    
    saved_job, created = SavedJob.objects.get_or_create(user=request.user, job=job)
    
    if not created:
        saved_job.delete()
        messages.success(request, "Job removed from saved list.")
    else:
        messages.success(request, "Job saved successfully.")
    
    return redirect('job-detail', pk=pk)

@login_required
def saved_jobs(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if profile.user_type != 'job_seeker':
        return redirect('job-list')
    
    saved = SavedJob.objects.filter(user=request.user).select_related('job')
    
    return render(request, 'jobs/saved_jobs.html', {
        'saved_jobs': saved
    })
    
@login_required
def update_application_status(request, pk):
    if request.method != 'POST':
        return redirect('employer-dashboard')
    application = get_object_or_404(JobApplication, pk=pk)
    
    if application.job.posted_by != request.user:
        messages.error(request, "Not authorized.")
        return redirect('employer-dashboard')
    
    new_status = request.POST.get('status')
    valid_statuses = dict(JobApplication.STATUS_CHOICES).keys()
    if new_status in valid_statuses:
        application.status = new_status
        application.save()
        messages.success(request, "Application status updated.")
        
    return redirect('employer-dashboard')