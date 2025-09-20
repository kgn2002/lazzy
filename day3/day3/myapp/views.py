from django.shortcuts import get_object_or_404, redirect, render
from . models import User
# Create your views here.

def form(request):
    return render(request,"register.html")




def insertuser(request):
    vuid=request.POST['user_id']
    vuname=request.POST['full_name']
    vuemail=request.POST['email_address']
    vucont=request.POST['contact']
    us=User(uid=vuid,uname=vuname,uemail=vuemail,ucont=vucont)
    us.save()
    return render(request,"index.html")


def viewuser(request):
    user=User.objects.all()
    return render(request,"viewuser.html",{'userdata':user})

def deleteuser(request, id):
    us=User.objects.filter(uid=id)
    us.delete()
    return redirect('/viewuser')

def update_user(request, id):
    user=get_object_or_404(User,uid=id)
    if request.method=="POST":
        user.uname=request.POST.get("full_name")
        user.uemail=request.POST.get("email_address")
        user.ucont=request.POST.get("contact")
        user.save()
        return redirect('/viewuser')
    return render(request, "edituser.html",{"user":user})

def home(request):
    return render(request,"home.html")