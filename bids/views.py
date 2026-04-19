from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Bid
from jobs.models import Job
from django.contrib import messages

@login_required
def submit_bid(request, job_id):
    if not request.user.is_freelancer:
        messages.error(request, "Only freelancers can submit bids.")
        return redirect('jobs:job_detail', pk=job_id)
    
    job = get_object_or_404(Job, id=job_id)
    if job.status != 'Open':
        messages.error(request, "This job is no longer open for bids.")
        return redirect('jobs:job_detail', pk=job_id)
    
    if Bid.objects.filter(job=job, freelancer=request.user).exists():
        messages.error(request, "You have already submitted a bid for this job.")
        return redirect('jobs:job_detail', pk=job_id)

    if request.method == 'POST':
        proposal = request.POST.get('proposal')
        amount = request.POST.get('amount')
        Bid.objects.create(
            job=job,
            freelancer=request.user,
            proposal=proposal,
            amount=amount
        )
        messages.success(request, "Bid submitted successfully!")
        return redirect('jobs:job_detail', pk=job_id)
    
    return redirect('jobs:job_detail', pk=job_id)

@login_required
def accept_bid(request, bid_id):
    bid = get_object_or_404(Bid, id=bid_id)
    if bid.job.client != request.user:
        messages.error(request, "You are not authorized to accept this bid.")
        return redirect('jobs:job_detail', pk=bid.job.id)
    
    # Update job and bid status
    bid.status = 'Accepted'
    bid.save()
    
    job = bid.job
    job.status = 'In Progress'
    job.assigned_freelancer = bid.freelancer
    job.save()
    
    # Reject other bids
    job.bids.exclude(id=bid_id).update(status='Rejected')
    
    messages.success(request, f"Bid accepted! Project is now in progress with {bid.freelancer.username}.")
    return redirect('jobs:job_detail', pk=job.id)

@login_required
def my_bids(request):
    if not request.user.is_freelancer:
        return redirect('home')
    bids = Bid.objects.filter(freelancer=request.user).order_by('-created_at')
    return render(request, 'bids/my_bids.html', {'bids': bids})
