from django.urls import path
from . import views

urlpatterns = [
    path("", views.landing, name="landing"),
    path("problems/", views.home, name="home"),
    path("sheet/", views.sheet, name="sheet"),
    path("patterns/", views.patterns, name="patterns"),
    path("ml/", views.ml_index, name="ml_index"),
    path("ml/<slug:slug>/", views.ml_detail, name="ml_detail"),
    path("dl/", views.dl_index, name="dl_index"),
    path("dl/<slug:slug>/", views.dl_detail, name="dl_detail"),
    path("system-design/", views.sd_index, name="sd_index"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("login/", views.login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),
    path("logout/", views.logout_view, name="logout"),
    path("api/progress/", views.update_progress, name="api_progress"),
    path("health/", views.health, name="health"),
    path("<slug:slug>/", views.detail, name="detail"),
]
