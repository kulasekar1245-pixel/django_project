from django import forms
from .models import Students
class StudentForm(forms.ModelForm):
    class Meta:
        model = Students
        fields = ['name','age','email','course']
    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age < 18:
            raise forms.ValidationError('age must be 18 or above')
        return age