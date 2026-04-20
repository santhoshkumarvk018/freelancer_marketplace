from django.db.models.signals import post_save
from django.dispatch import receiver
from bids.models import Bid
from chat.models import Message
from jobs.models import Job
from .models import Notification

@receiver(post_save, sender=Bid)
def notify_bid_updates(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            user=instance.job.client,
            notification_type='new_bid',
            message=f"New bid received on '{instance.job.title}' from {instance.freelancer.username}",
            link=f"/jobs/{instance.job.id}/"
        )
    elif instance.status == 'Accepted':
        Notification.objects.create(
            user=instance.freelancer,
            notification_type='freelancer_selected',
            message=f"Congratulations! You have been selected for '{instance.job.title}'",
            link=f"/jobs/{instance.job.id}/"
        )

@receiver(post_save, sender=Message)
def notify_new_message(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            user=instance.receiver,
            notification_type='new_message',
            message=f"New message from {instance.sender.username} regarding '{instance.job.title}'",
            link=f"/chat/{instance.job.id}/{instance.sender.id}/"
        )

@receiver(post_save, sender=Job)
def notify_job_completed(sender, instance, **kwargs):
    if instance.status == 'Completed' and instance.assigned_freelancer:
        Notification.objects.create(
            user=instance.assigned_freelancer,
            notification_type='job_completed',
            message=f"Job '{instance.title}' has been marked as completed. Please check your dashboard.",
            link="/accounts/dashboard/"
        )
