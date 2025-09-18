from django.urls import path
from . import views


urlpatterns=[
    path("",views.form,name='form'),
    path("ins/",views.insertuser,name='insertuser'),
    path("viewuser/",views.viewuser,name="viewuser")
]