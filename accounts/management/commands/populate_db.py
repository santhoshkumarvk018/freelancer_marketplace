from django.core.management.base import BaseCommand
from accounts.models import User, Profile
from jobs.models import Job
from django.utils import timezone

class Command(BaseCommand):
    help = 'Populate the database with sample data'

    def handle(self, *args, **kwargs):
        # Create a Client
        client, created = User.objects.get_or_create(
            username='sample_client',
            defaults={'email': 'client@example.com', 'is_client': True}
        )
        if created:
            client.set_password('password123')
            client.save()
            Profile.objects.get_or_create(user=client)
            self.stdout.write(self.style.SUCCESS('Created client: sample_client'))

        # Create a Freelancer
        freelancer, created = User.objects.get_or_create(
            username='sample_freelancer',
            defaults={'email': 'freelancer@example.com', 'is_freelancer': True}
        )
        if created:
            freelancer.set_password('password123')
            freelancer.save()
            Profile.objects.get_or_create(user=freelancer, bio="Expert Developer", skills="Python, Django, React")
            self.stdout.write(self.style.SUCCESS('Created freelancer: sample_freelancer'))

        # Create Sample Jobs
        jobs_data = [
            {
                'title': 'E-commerce Website Development',
                'description': 'We need a professional Django developer to build a full-featured e-commerce platform with payment integration and a modern UI.',
                'budget': 150000.00
            },
            {
                'title': 'Mobile App UI/UX Design',
                'description': 'Looking for a designer to create a stunning Glassmorphism UI for our new fintech app. Must be proficient in Figma.',
                'budget': 45000.00
            },
            {
                'title': 'Python Data Scraping Bot',
                'description': 'Need a script to scrape product data from various real estate websites and save them into a CSV format.',
                'budget': 15000.00
            },
            {
                'title': 'SEO Optimization for Blog',
                'description': 'Help us improve the ranking of our tech blog. Focus on keyword research and backlink strategy.',
                'budget': 25000.00
            }
        ]

        for data in jobs_data:
            job, created = Job.objects.get_or_create(
                title=data['title'],
                defaults={
                    'client': client,
                    'description': data['description'],
                    'budget': data['budget'],
                    'status': 'Open'
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created job: {data["title"]}'))

        self.stdout.write(self.style.SUCCESS('Database populated successfully!'))
