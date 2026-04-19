from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Message
from jobs.models import Job
from django.db.models import Q
from django.contrib import messages

@login_required
def messages_list(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    
    # Check if user is part of the job
    if request.user != job.client and request.user != job.assigned_freelancer:
        messages.error(request, "You are not authorized to view this chat.")
        return redirect('home')
    
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            receiver = job.assigned_freelancer if request.user == job.client else job.client
            Message.objects.create(
                job=job,
                sender=request.user,
                receiver=receiver,
                content=content
            )
            return redirect('chat:messages_list', job_id=job.id)
    
    chat_messages = Message.objects.filter(job=job).order_by('timestamp')
    return render(request, 'chat/messages.html', {'job': job, 'chat_messages': chat_messages})
