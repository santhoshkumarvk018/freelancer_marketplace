from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from accounts.models import User
from jobs.models import Job
from bids.models import Bid
from chat.models import Message
from reviews.models import Review
from django.contrib import messages

def is_admin(user):
    return user.is_superuser or user.is_staff

@user_passes_test(is_admin)
def dashboard_view(request):
    context = {
        'total_users': User.objects.count(),
        'total_jobs': Job.objects.count(),
        'total_bids': Bid.objects.count(),
        'recent_jobs': Job.objects.order_by('-created_at')[:10],
        'recent_users': User.objects.order_by('-date_joined')[:10],
    }
    return render(request, 'admin_dashboard/dashboard.html', context)

@user_passes_test(is_admin)
def manage_users(request):
    users = User.objects.all()
    return render(request, 'admin_dashboard/users.html', {'users': users})

@user_passes_test(is_admin)
def toggle_block_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.is_blocked = not user.is_blocked
    user.save()
    messages.success(request, f"User {user.username} {'blocked' if user.is_blocked else 'unblocked'} successfully.")
    return redirect('admin_dashboard:manage_users')

@user_passes_test(is_admin)
def manage_jobs(request):
    jobs = Job.objects.all()
    return render(request, 'admin_dashboard/jobs.html', {'jobs': jobs})

@user_passes_test(is_admin)
def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    job.delete()
    messages.success(request, "Job deleted successfully.")
    return redirect('admin_dashboard:manage_jobs')

@user_passes_test(is_admin)
def monitor_messages(request):
    messages_list = Message.objects.all().order_by('-timestamp')
    return render(request, 'admin_dashboard/messages.html', {'chat_messages': messages_list})

@user_passes_test(is_admin)
def monitor_payments(request):
    from payments.models import Transaction
    transactions = Transaction.objects.all().order_by('-created_at')
    return render(request, 'admin_dashboard/payments.html', {'transactions': transactions})

@user_passes_test(is_admin)
def manage_bids(request):
    bids = Bid.objects.select_related('job', 'freelancer', 'job__client').all().order_by('-created_at')
    return render(request, 'admin_dashboard/manage_bids.html', {'bids': bids})

@user_passes_test(is_admin)
def delete_bid(request, bid_id):
    bid = get_object_or_404(Bid, id=bid_id)
    bid.delete()
    messages.success(request, "Bid removed successfully.")
    return redirect('admin_dashboard:manage_bids')
