from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm, ProfileUpdateForm
from .models import Profile


# Create your views here.
# User Registration View
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            
            user = form.save()
            
            user_type = form.cleaned_data.get('user_type')
            profile, _ = Profile.objects.get_or_create(user=user)
            profile.user_type = user_type
            profile.save()
            
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account Created for {username}!')
            return redirect('login')
    else:
        form = UserRegisterForm()
        
    return render(request, 'accounts/register.html', {'form': form})


# Profile Update View
@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=profile
        )
        if form.is_valid():
            try:    
                form.save()
                messages.success(request, 'Your profile has been updated!')
                return redirect('profile')
            except Exception:
                messages.error(request, 'Profile update failed. Try again.')
    else:
        form = ProfileUpdateForm(instance=profile)
    
    return render(request, 'accounts/profile.html', {'form': form})
