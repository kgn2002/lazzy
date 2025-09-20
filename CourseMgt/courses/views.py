from django.shortcuts import redirect, render
from . models import Course
from .forms import CourseForm

# Create your views here.
def homes(request):
    return render(request,"base.html")

def add_course(request):
    if request.method=="POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_courses')
    else:
        form = CourseForm()
    return render(request,'addcoures.html',{'form':form})

def view_courses(request):
    courses=Course.objects.all()
    return render(request, 'view_course.html', {'courses': courses})
