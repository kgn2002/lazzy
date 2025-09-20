from django import forms
from . models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields=['roll','student_name','course']
        widgets={
            'roll':forms.TextInput(attrs={'class':'form-control'}),
            'student_name':forms.TextInput(attrs={'class':'form-control'}),
            'course':forms.TextInput(attrs={'class':'form-control'})
        }