from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import user_passes_test
from .models import Transaction
from jobs.models import Job
from django.contrib import messages
import razorpay
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponseBadRequest
import os

def is_admin(user):
    return user.is_superuser or user.is_staff

@user_passes_test(is_admin)
def transaction_list(request):
    transactions = Transaction.objects.all().order_by('-created_at')
    return render(request, 'payments/transaction_list.html', {'transactions': transactions})

def initiate_payment(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    if job.client != request.user:
        return redirect('home')
    
    # DEBUG: See what keys are being loaded
    razor_id = str(settings.RAZORPAY_KEY_ID).strip()
    print(f"[DEBUG] Razorpay Key ID: '{razor_id}'")
    
    # MOCK MODE DETECTION
    is_mock = 'sample' in razor_id.lower() or 'your_' in razor_id.lower() or not razor_id.startswith('rzp_')
    
    if is_mock:
        print("[DEBUG] Triggering MOCK MODE")
        transaction, created = Transaction.objects.get_or_create(
            job=job,
            defaults={'amount': job.budget}
        )
        return render(request, 'payments/mock_pay.html', {'job': job, 'transaction': transaction})

    # ACTUAL RAZORPAY FLOW
    try:
        print("[DEBUG] Triggering ACTUAL RAZORPAY FLOW")
        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        
        amount = int(job.budget * 100) # Amount in paise
        order_data = {
            'amount': amount,
            'currency': 'INR',
            'payment_capture': '1'
        }
        
        razorpay_order = client.order.create(data=order_data)
        
        transaction, created = Transaction.objects.get_or_create(
            job=job,
            defaults={'amount': job.budget}
        )
        transaction.razorpay_order_id = razorpay_order['id']
        transaction.save()

        context = {
            'order': razorpay_order,
            'job': job,
            'key_id': settings.RAZORPAY_KEY_ID
        }
        return render(request, 'payments/pay.html', context)
    except Exception as e:
        print(f"[ERROR] Razorpay Error: {str(e)}")
        messages.error(request, f"Payment system error: {str(e)}. (Hint: Check your .env keys or use Mock Mode)")
        return redirect('jobs:job_detail', pk=job.id)

def mock_payment_success(request, transaction_id):
    transaction = get_object_or_404(Transaction, id=transaction_id)
    transaction.status = 'Completed'
    transaction.razorpay_payment_id = 'pay_MOCK_SUCCESS'
    transaction.save()
    
    job = transaction.job
    job.status = 'In Progress'
    job.save()

    messages.success(request, f"MOCK PAYMENT SUCCESS: Payment recorded for {transaction.job.title}!")
    return redirect('jobs:job_detail', pk=transaction.job.id)

@csrf_exempt
def payment_callback(request):
    if request.method == "POST":
        payment_id = request.POST.get('razorpay_payment_id', '')
        order_id = request.POST.get('razorpay_order_id', '')
        signature = request.POST.get('razorpay_signature', '')

        params_dict = {
            'razorpay_order_id': order_id,
            'razorpay_payment_id': payment_id,
            'razorpay_signature': signature
        }

        try:
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
            client.utility.verify_payment_signature(params_dict)
            transaction = get_object_or_404(Transaction, razorpay_order_id=order_id)
            transaction.status = 'Completed'
            transaction.razorpay_payment_id = payment_id
            transaction.razorpay_signature = signature
            transaction.save()
            
            messages.success(request, f"Payment successful!")
            return redirect('jobs:job_detail', pk=transaction.job.id)
        except Exception as e:
            messages.error(request, "Payment verification failed.")
            return redirect('home')
    return HttpResponseBadRequest()
