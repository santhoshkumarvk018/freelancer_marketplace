from django import forms
from .models import Job

class JobPostForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'description', 'budget']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter job title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Describe the project requirements', 'rows': 5}),
            'budget': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter your budget (₹)'}),
        }
