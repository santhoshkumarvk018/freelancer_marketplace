from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import UserRegistrationForm
from django.contrib.auth.decorators import login_required
from jobs.models import Job

def register_view(request):
    initial_role = request.GET.get('role')
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Registration successful. Welcome {user.username}!")
            return redirect('accounts:dashboard')
    else:
        form = UserRegistrationForm(initial={'role': initial_role})
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                if user.is_blocked:
                    messages.error(request, "Your account has been blocked. Please contact admin.")
                    return redirect('accounts:login')
                login(request, user)
                return redirect('accounts:dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('home')

@login_required
def dashboard_view(request):
    if request.user.is_client:
        posted_jobs = request.user.posted_jobs.all().order_by('-created_at')
        stats = {
            'total_jobs': posted_jobs.count(),
            'active_jobs': posted_jobs.filter(status__in=['Open', 'In Progress']).count(),
            'completed_jobs': posted_jobs.filter(status='Completed').count(),
        }
        return render(request, 'accounts/client_dashboard.html', {
            'jobs': posted_jobs[:5],
            'stats': stats
        })
    elif request.user.is_freelancer:
        my_bids = request.user.submitted_bids.all().order_by('-created_at')
        stats = {
            'total_bids': my_bids.count(),
            'jobs_won': my_bids.filter(status='Accepted').count(),
            'total_earnings': sum(bid.amount for bid in my_bids.filter(status='Accepted', job__status='Completed')),
        }
        return render(request, 'accounts/freelancer_dashboard.html', {
            'bids': my_bids[:5],
            'stats': stats,
            'saved_jobs_count': request.user.saved_jobs.count()
        })
    else:
        return redirect('admin_dashboard:dashboard')

@login_required
def toggle_save_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    if request.user.saved_jobs.filter(id=job_id).exists():
        request.user.saved_jobs.remove(job)
        messages.info(request, "Job removed from saved items.")
    else:
        request.user.saved_jobs.add(job)
        messages.success(request, "Job saved successfully.")
    return redirect(request.META.get('HTTP_REFERER', 'jobs:browse_jobs'))

@login_required
def saved_jobs_view(request):
    jobs = request.user.saved_jobs.all()
    return render(request, 'accounts/saved_jobs.html', {'jobs': jobs})
