from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Review
from jobs.models import Job
from django.contrib import messages
from django.db.models import Avg

@login_required
def create_review(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    if job.client != request.user:
        messages.error(request, "Only clients can provide feedback.")
        return redirect('jobs:job_detail', pk=job_id)
    
    if job.status != 'Completed':
        messages.error(request, "Reviews can only be given after job completion.")
        return redirect('jobs:job_detail', pk=job_id)
    
    if hasattr(job, 'review'):
        messages.info(request, "Review already submitted.")
        return redirect('accounts:dashboard')

    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        
        Review.objects.create(
            job=job,
            reviewer=request.user,
            reviewee=job.assigned_freelancer,
            rating=rating,
            comment=comment
        )
        
        # Update freelancer's average rating
        freelancer_profile = job.assigned_freelancer.profile
        avg_rating = Review.objects.filter(reviewee=job.assigned_freelancer).aggregate(Avg('rating'))['rating__avg']
        freelancer_profile.rating = avg_rating
        freelancer_profile.save()
        
        messages.success(request, "Review submitted successfully!")
        return redirect('accounts:dashboard')
    
    return render(request, 'reviews/create_review.html', {'job': job})
