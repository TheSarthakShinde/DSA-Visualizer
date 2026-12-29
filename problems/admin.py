from django.contrib import admin
from .models import UserProblemProgress, DailyActivity, UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "created_at")
    search_fields = ("user__username", "user__email", "phone")


@admin.register(UserProblemProgress)
class UserProblemProgressAdmin(admin.ModelAdmin):
    list_display = ("user", "problem_key", "solved", "preferred_mode", "confidence", "next_review_date", "last_practiced_at")
    list_filter = ("solved", "preferred_mode", "confidence")
    search_fields = ("user__username", "user__email", "problem_key")


@admin.register(DailyActivity)
class DailyActivityAdmin(admin.ModelAdmin):
    list_display = ("user", "date", "count")
    list_filter = ("date",)
    search_fields = ("user__username", "user__email")
