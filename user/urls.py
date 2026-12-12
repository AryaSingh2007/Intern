from django.urls import path
from . import views
urlpatterns=[
    path("",views.index),
    path("index/",views.index),
    path("about/",views.about),
    path("internship/",views.inter),
    path("job/",views.jobs),
    path("company/",views.comp),
    path("login/",views.login),
    path("register/",views.register),
    path("contact/",views.contact),
    path("student/",views.student),
    path("data/",views.inter_data),
]