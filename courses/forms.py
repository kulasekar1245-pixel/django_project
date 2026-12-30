from django import forms
from .models import Course


class CourseForm(forms.ModelForm):

    class Meta:
        model = Course
        fields = ['title', 'duration', 'fee', 'is_active']

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter course title'
            }),
            'duration': forms.NumberInput(attrs={
                'placeholder': 'Duration in months',
                'min': 1
            }),
            'fee': forms.NumberInput(attrs={
                'placeholder': 'Course fee',
                'min': 0,
                'step': '0.01'
            }),
            'is_active': forms.CheckboxInput(),
        }

    def clean_title(self):
        title = self.cleaned_data['title']

        if len(title.strip()) < 3:
            raise forms.ValidationError(
                "Course title must contain at least 3 characters."
            )

        return title

    def clean_duration(self):
        duration = self.cleaned_data['duration']

        if duration <= 0:
            raise forms.ValidationError(
                "Duration must be greater than 0."
            )

        return duration

    def clean_fee(self):
        fee = self.cleaned_data['fee']

        if fee < 0:
            raise forms.ValidationError(
                "Fee cannot be negative."
            )

        return fee
