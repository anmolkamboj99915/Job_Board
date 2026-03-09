from django import forms
from .models import Job

class JobCreateForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = [
            'title', 
            'company_name', 
            'location', 
            'salary', 
            'description',
            'category', 
            'status', 
        ]
    
    def clean_title(self):
        title = self.cleaned_data.get("title", "").strip()
        if not title:
            raise forms.ValidationError("Job title cannot be empty.")
        return title
    
    def clean_description(self):
        description = self.cleaned_data.get("description", "").strip()
        if not description:
            raise forms.ValidationError("Description cannot be empty.")
        return description
    
    def clean(self):
        cleaned_data = super().clean()
        
        for field in ["company_name", "location", "salary"]:
            value = cleaned_data.get(field, "")
            if isinstance(value, str):
                value = value.strip()
                if not value:
                    self.add_error(field, "This field cannot be empty.")
                cleaned_data[field] = value
        
        return cleaned_data
    