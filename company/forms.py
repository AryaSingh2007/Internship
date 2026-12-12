from django import forms
from .models import Internship

class InternshipForm(forms.ModelForm):

    class Meta:
        model = Internship

        fields = [
            'title',
            'category',
            'description',
            'skills',
            'duration',
            'stipend',
            'location',
            'mode',
            'vacancies',
            'last_date',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'eg : Python Developer Intern'
            }),

            'category': forms.TextInput(attrs={
                'placeholder': 'eh : AI/ML,Web Development'
            }),

            'description': forms.Textarea(attrs={
                'placeholder': 'Describe the internship...',
                'rows': 4
            }),

            'skills': forms.TextInput(attrs={
                'placeholder': 'eg : HTML,CSS,Python,Django'
            }),

            'duration': forms.TextInput(attrs={
                'placeholder': 'e.g. 3 Months'
            }),

            'stipend': forms.NumberInput(attrs={
                'placeholder': 'Enter stipend amount'
            }),

            'location': forms.TextInput(attrs={
                'placeholder': 'Enter internship location'
            }),

            'mode': forms.Select(),

            'vacancies': forms.NumberInput(attrs={
                'placeholder': 'Enter number of vacancies'
            }),

            'last_date': forms.DateInput(attrs={
                'type': 'date'
            }),
        }