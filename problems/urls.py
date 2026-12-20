from django.urls import path
from . import views

urlpatterns = [
    path("", views.landing, name="landing"),
    path("problems/", views.home, name="home"),
    path("<slug:slug>/", views.detail, name="detail"),
]