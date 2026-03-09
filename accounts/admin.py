from django.contrib import admin
from .models import Profile

# Register your models here.

class ProfileAdmin(admin.ModelAdmin):
    list_display = ('get_username', 'user_type')
    search_fields = ('user__username', 'user__email')
    list_filter = ('user_type',)
    
    def get_username(self, obj):
        return obj.user.username if obj.user else "Orphan"
    get_username.short_description = "User"

admin.site.register(Profile, ProfileAdmin)
