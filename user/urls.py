from django.urls import path
from . import views
urlpatterns=[
    path("",views.index),
    path("index/",views.index),
    path("about/",views.about,),
    path("internship/",views.inter,name='inter'),
    path("job/",views.jobs,name='job'),
    path("company/",views.comp,name='company'),
    path("login/",views.login),
    path("register/",views.register),
    path("contact/",views.contact),
    path("student/",views.student,name='student'),
    path("data/",views.inter_data),
]