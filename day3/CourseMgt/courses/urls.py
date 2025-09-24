from . import views
from django.urls import path

urlpatterns = [
    path("",views.homes,name="homes"),
    path("add_course/",views.add_course,name="add_course"),
    path("view_courses/",views.view_courses,name="view_courses"),
]