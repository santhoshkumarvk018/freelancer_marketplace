from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import user_passes_test
from .models import Transaction
from jobs.models import Job
from django.contrib import messages

def is_admin(user):
    return user.is_superuser or user.is_staff

@user_passes_test(is_admin)
def transaction_list(request):
    transactions = Transaction.objects.all().order_by('-created_at')
    return render(request, 'payments/transaction_list.html', {'transactions': transactions})

def process_payment(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    if job.client != request.user:
        return redirect('home')
    
    # Simulate payment processing
    Transaction.objects.get_or_create(
        job=job,
        defaults={'amount': job.budget, 'status': 'Completed'}
    )
    messages.success(request, f"Payment of ${job.budget} processed for {job.title}.")
    return redirect('jobs:job_detail', pk=job.id)
