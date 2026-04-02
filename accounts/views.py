from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import redirect, render

from .forms import RegisterForm
from .models import Profile


def home(request):
    return render(request, 'accounts/home.html')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Your account was created. You are now signed in.')
            return redirect('reports_dashboard')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})
