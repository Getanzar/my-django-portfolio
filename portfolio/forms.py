from django import forms
from .models import ContactMessage, ProjectInquiry

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your Message'}),
        }


class ProjectInquiryForm(forms.ModelForm):
    class Meta:
        model = ProjectInquiry
        fields = ["name", "email", "service", "budget", "timeline", "details"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Your name", "autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "you@example.com", "autocomplete": "email"}),
            "service": forms.Select(attrs={"class": "form-select"}),
            "budget": forms.Select(attrs={"class": "form-select"}),
            "timeline": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. 4–6 weeks"}),
            "details": forms.Textarea(attrs={"class": "form-control", "placeholder": "What are you looking to build?", "rows": 5}),
        }
