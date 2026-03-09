from django.urls import path
from . import views

urlpatterns = [
    path('', views.job_list, name='job-list'),
    path('create/', views.create_job, name='create-job'),
    path('applied/', views.applied_jobs, name='applied-jobs'),
    path('dashboard/', views.employer_dashboard, name='employer-dashboard'),
    path('saved/', views.saved_jobs, name='saved-jobs'),
    path('application/<int:pk>/status/', views.update_application_status, name='update-application-status'),

    # dynamic job routes
    path('<int:pk>/', views.job_detail, name='job-detail'),
    path('<int:pk>/apply/', views.apply_job, name='apply-job'),
    path('<int:pk>/edit/', views.edit_job, name='edit-job'),
    path('<int:pk>/delete/', views.delete_job, name='delete-job'),
    path('<int:pk>/save/', views.toggle_save_job, name='toggle-save-job'),
]