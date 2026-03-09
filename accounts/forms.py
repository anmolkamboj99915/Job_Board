from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile, USER_TYPE_CHOICES

# User Registration Form
class UserRegisterForm(UserCreationForm):
    
    user_type = forms.ChoiceField(
        choices=USER_TYPE_CHOICES,
        required=True
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'user_type', 'password1', 'password2']
        
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already registered.")
        return email
    
    
        
# Profile Update Form
class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['profile_image', 'resume', 'bio']