from django.urls import path,include
from . import views

urlpatterns = [
    path("",views.homes,name="homes"),
    path("add_student/",views.add_student,name="add_student"),
    path("view_student/",views.view_student,name="view_student"),

]