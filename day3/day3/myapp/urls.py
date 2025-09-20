from django.urls import path
from . import views


urlpatterns=[
    path("",views.form,name='form'),
    path("ins/",views.insertuser,name='insertuser'),
    path("viewuser/",views.viewuser,name="viewuser"),
    path("del/<int:id>/",views.deleteuser,name="deleteusers"),
    path("edit/<int:id>/",views.update_user,name="update_user"),
    path("home/",views.home,name="home"),
]