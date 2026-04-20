from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Message
from jobs.models import Job
from django.db.models import Q
from django.contrib import messages

from django.contrib.auth import get_user_model

User = get_user_model()

@login_required
def messages_list(request, job_id, receiver_id):
    job = get_object_or_404(Job, id=job_id)
    receiver = get_object_or_404(User, id=receiver_id)
    
    # Check if user is part of the job (either client or the specific freelancer)
    if request.user != job.client and request.user.id != receiver_id:
        if request.user.is_freelancer and receiver != job.client:
             messages.error(request, "You are not authorized to view this chat.")
             return redirect('home')
    
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            Message.objects.create(
                job=job,
                sender=request.user,
                receiver=receiver,
                content=content
            )
            return redirect('chat:messages_list', job_id=job.id, receiver_id=receiver_id)
    
    # Filter messages between these two specific users for this job
    chat_messages = Message.objects.filter(
        job=job
    ).filter(
        Q(sender=request.user, receiver=receiver) | 
        Q(sender=receiver, receiver=request.user)
    ).order_by('timestamp')
    
    # Mark messages as seen
    chat_messages.filter(receiver=request.user, is_seen=False).update(is_seen=True)
    
    return render(request, 'chat/messages.html', {
        'job': job, 
        'receiver': receiver,
        'chat_messages': chat_messages
    })

@login_required
def chat_redirect(request, job_id):
    """Redirects legacy /chat/job_id/ URLs to the new /chat/job_id/receiver_id/ format."""
    job = get_object_or_404(Job, id=job_id)
    
    if request.user == job.client:
        if job.assigned_freelancer:
            return redirect('chat:messages_list', job_id=job.id, receiver_id=job.assigned_freelancer.id)
        else:
            # If no one hired yet, find the last person the client messaged for this job
            last_msg = Message.objects.filter(job=job, sender=request.user).order_by('-timestamp').first()
            if last_msg:
                return redirect('chat:messages_list', job_id=job.id, receiver_id=last_msg.receiver.id)
            
            messages.info(request, "Please select a bidder to message from the job details page.")
            return redirect('jobs:job_detail', pk=job.id)
    else:
        # Freelancer always talks to the client
        return redirect('chat:messages_list', job_id=job.id, receiver_id=job.client.id)
