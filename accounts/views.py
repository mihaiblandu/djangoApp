# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profile
from .decorators import admin_required

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Profile is created automatically via signals
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('blog:home')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def profile(request):
    return render(request, 'accounts/profile.html', {
        'user': request.user,
        'profile': request.user.profile
    })

@admin_required
def user_list(request):
    profiles = Profile.objects.select_related('user').all()
    return render(request, 'accounts/user_list.html', {'profiles': profiles})

@admin_required
def change_user_role(request, user_id):
    if request.method == 'POST':
        try:
            profile = Profile.objects.get(user_id=user_id)
            new_role = request.POST.get('role')
            if new_role in ['admin', 'editor', 'author']:
                profile.role = new_role
                profile.save()
                messages.success(request, f'User role updated to {new_role}')
            else:
                messages.error(request, 'Invalid role selected')
        except Profile.DoesNotExist:
            messages.error(request, 'User not found')
    return redirect('accounts:user_list')