from django.http import HttpResponse
from django.shortcuts import render


def homepage(request):
    return render(request,'index.html')

def index(request):
    return HttpResponse("My Django Application")

def home(request):
    return HttpResponse("Welcome to home page")