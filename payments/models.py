from django.db import models
from django.conf import settings
from jobs.models import Job

class Transaction(models.Model):
    job = models.OneToOneField(Job, on_delete=models.CASCADE, related_name='transaction')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default='Pending') # Pending, Completed
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Transaction for {self.job.title} - {self.status}"
