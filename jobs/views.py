from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Job
from .forms import JobPostForm
from django.contrib import messages
from bids.models import Bid

def browse_jobs(request):
    query = request.GET.get('q')
    min_budget = request.GET.get('min_budget')
    max_budget = request.GET.get('max_budget')
    job_type = request.GET.get('job_type')
    experience = request.GET.get('experience')
    
    jobs = Job.objects.filter(status='Open')
    
    if query:
        jobs = jobs.filter(title__icontains=query) | jobs.filter(description__icontains=query)
    if min_budget:
        try:
            jobs = jobs.filter(budget__gte=min_budget)
        except ValueError: pass
    if max_budget:
        try:
            jobs = jobs.filter(budget__lte=max_budget)
        except ValueError: pass
    if job_type:
        jobs = jobs.filter(job_type=job_type)
    if experience:
        jobs = jobs.filter(experience_level=experience)
        
    jobs = jobs.order_by('-created_at')
    return render(request, 'jobs/browse_jobs.html', {
        'jobs': jobs, 
        'query': query,
        'min_budget': min_budget,
        'max_budget': max_budget,
        'selected_job_type': job_type,
        'selected_experience': experience
    })

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    bids = job.bids.all()
    user_bid = None
    if request.user.is_authenticated and request.user.is_freelancer:
        user_bid = Bid.objects.filter(job=job, freelancer=request.user).first()
    
    return render(request, 'jobs/job_detail.html', {
        'job': job, 
        'bids': bids,
        'user_bid': user_bid
    })

@login_required
def post_job(request):
    if not request.user.is_client:
        messages.error(request, "Only clients can post jobs.")
        return redirect('home')
    
    if request.method == 'POST':
        form = JobPostForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.client = request.user
            job.save()
            messages.success(request, "Job posted successfully!")
            return redirect('accounts:dashboard')
    else:
        form = JobPostForm()
    return render(request, 'jobs/post_job.html', {'form': form})

@login_required
def my_jobs(request):
    if request.user.is_client:
        jobs = Job.objects.filter(client=request.user).order_by('-created_at')
    elif request.user.is_freelancer:
        jobs = Job.objects.filter(assigned_freelancer=request.user).order_by('-created_at')
    else:
        jobs = []
    return render(request, 'jobs/my_jobs.html', {'jobs': jobs})

@login_required
def complete_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if job.client != request.user:
        messages.error(request, "Not authorized.")
        return redirect('jobs:job_detail', pk=pk)
    
    job.status = 'Completed'
    job.save()
    messages.success(request, "Project marked as completed! You can now leave a review.")
    return redirect('reviews:create_review', job_id=job.id)

def categories_view(request):
    categories = [
        {'name': 'Web Development', 'icon': 'fas fa-code', 'count': '1,245'},
        {'name': 'Mobile Apps', 'icon': 'fas fa-mobile-alt', 'count': '850'},
        {'name': 'Graphic Design', 'icon': 'fas fa-palette', 'count': '2,100'},
        {'name': 'Writing & Content', 'icon': 'fas fa-pen-nib', 'count': '1,500'},
        {'name': 'Marketing', 'icon': 'fas fa-chart-line', 'count': '920'},
        {'name': 'Video & Animation', 'icon': 'fas fa-video', 'count': '430'},
        {'name': 'Data Science', 'icon': 'fas fa-database', 'count': '310'},
        {'name': 'Business', 'icon': 'fas fa-briefcase', 'count': '670'},
    ]
    return render(request, 'jobs/categories.html', {'categories': categories})
