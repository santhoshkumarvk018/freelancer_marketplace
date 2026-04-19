from django.db import models
from django.conf import settings

class Job(models.Model):
    STATUS_CHOICES = [
        ('Open', 'Open'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    ]

    client = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='posted_jobs')
    title = models.CharField(max_length=200)
    description = models.TextField()
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Open')
    assigned_freelancer = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='assigned_jobs'
    )
    
    # Feature 5: Deadlines
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    
    # Feature 10: Skills/Tags
    skills_required = models.CharField(max_length=255, blank=True, null=True, help_text="Comma separated skills")
    
    # Feature 3: Advanced Filtering levels
    EXPERIENCE_CHOICES = [
        ('Entry', 'Entry Level'),
        ('Intermediate', 'Intermediate'),
        ('Expert', 'Expert'),
    ]
    experience_level = models.CharField(max_length=50, choices=EXPERIENCE_CHOICES, default='Intermediate')
    
    JOB_TYPE_CHOICES = [
        ('Fixed', 'Fixed Price'),
        ('Hourly', 'Hourly Rate'),
    ]
    job_type = models.CharField(max_length=50, choices=JOB_TYPE_CHOICES, default='Fixed')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    @property
    def remaining_days(self):
        if self.end_date:
            from datetime import date
            delta = self.end_date - date.today()
            return delta.days
        return None

class Report(models.Model):
    REPORT_TYPES = [
        ('fake_job', 'Fake Job'),
        ('spam_user', 'Spam User'),
        ('other', 'Other'),
    ]
    reporter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE, null=True, blank=True)
    user_to_report = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True, related_name='user_reports')
    report_type = models.CharField(max_length=50, choices=REPORT_TYPES)
    reason = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Report by {self.reporter.username}"
