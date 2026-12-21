from django.urls import path
from . import views

urlpatterns = [
    path("", views.landing, name="landing"),
    path("problems/", views.home, name="home"),
    path("sheet/", views.sheet, name="sheet"),
    path("login/", views.login_view, name="login"),
    path("<slug:slug>/", views.detail, name="detail"),
]
