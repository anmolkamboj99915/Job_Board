from django.contrib import admin
from .models import Job, JobApplication, Category


# Register your models here.
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company_name', 'location', 'posted_by', 'created_at')
    search_fields = ('title', 'company_name', 'location')
    list_filter = ('created_at', 'posted_by')
    ordering = ('-created_at',)
    
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('get_job', 'get_applicant', 'applied_at')
    search_fields = ('job__title', 'applicant__username')
    list_filter = ('applied_at',)
    
    def get_job(self, obj):
        return obj.job.title if obj.job_id else "Unknown Job"
    get_job.short_description = "Job"
    
    def get_applicant(self, obj):
        return obj.applicant.username if obj.applicant_id else "Unknown User"
    get_applicant.short_description = "Applicant"
    
admin.site.register(Job, JobAdmin)
admin.site.register(JobApplication, JobApplicationAdmin)

class CategoryAdmin(admin.ModelAdmin):
    search_fields = ('name',)
    ordering = ('name',)

admin.site.register(Category, CategoryAdmin)

    