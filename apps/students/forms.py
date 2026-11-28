from django import forms
from .models import Student
import re

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name','last_name', 'phone_number', 'subject',  'photo']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name':forms.TextInput(attrs={'class':'form-control'}),
            'phone_number': forms.NumberInput(attrs={'class': 'form-control'}),
            'subject': forms.Select(attrs={'class': 'form-control'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
        }

    def clean_first_name(self):
        first_name = self.cleaned_data.get('first_name')
        if not all(x.isalpha() or x.isspace() for x in first_name):
            raise forms.ValidationError("First name should only contain letters and spaces.")
        return first_name
    
    def clean_last_name(self):
        last_name = self.cleaned_data.get('last_name')
        if not all(x.isalpha() or x.isspace() for x in last_name):
            raise forms.ValidationError("Full name should only contain letters and spaces.")
        return last_name

    def clean_phone_number(self):
        phone_number = self.cleaned_data.get('phone_number')
        if not re.fullmatch(r'^\d{9,15}$', str(phone_number)):
            raise forms.ValidationError("Phone number should be between 9 and 15 digits.")
        return phone_number