from django.shortcuts import redirect, render
from . models import Student
from .forms import StudentForm
from django.contrib import messages

# Create your views here.

def homes(request):
    return render(request, "home.html")

def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student record added successfully!")
            return redirect('view_student')
    else:
        form = StudentForm()
    
    return render(request, 'add_student.html', {'form': form})
    
def view_student(request):
    students = Student.objects.all()
    return render(request, 'view_student.html', {'students': students})
