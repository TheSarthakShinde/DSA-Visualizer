from datetime import timedelta
from django.conf import settings
from django.db import models
from django.utils import timezone

# Spaced repetition intervals in days: 1 -> 3 -> 7 -> 21
REVISION_INTERVALS = [1, 3, 7, 21]


class UserProblemProgress(models.Model):
    MODE_CHOICES = [
        ("learn", "Learn"),
        ("practice", "Practice"),
    ]
    CONFIDENCE_CHOICES = [
        ("", "Unrated"),
        ("hard", "Hard"),
        ("easy", "Easy"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="problem_progress",
    )
    problem_key = models.CharField(max_length=120, db_index=True)
    solved = models.BooleanField(default=False)
    preferred_mode = models.CharField(max_length=16, choices=MODE_CHOICES, default="learn")
    confidence = models.CharField(max_length=16, choices=CONFIDENCE_CHOICES, default="", blank=True)
    revision_stage = models.PositiveSmallIntegerField(default=0)
    next_review_date = models.DateField(null=True, blank=True, db_index=True)
    review_count = models.PositiveIntegerField(default=0)
    notes = models.TextField(default="", blank=True)
    last_practiced_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("user", "problem_key")
        ordering = ["-last_practiced_at"]

    def schedule_review(self, rating: str) -> None:
        """Update spaced revision schedule based on Easy / Hard rating."""
        today = timezone.localdate()
        self.confidence = rating
        self.review_count += 1
        if rating == "hard":
            self.revision_stage = 0
            interval_days = REVISION_INTERVALS[0]
        elif rating == "easy":
            interval_days = REVISION_INTERVALS[min(self.revision_stage, len(REVISION_INTERVALS) - 1)]
            self.revision_stage = min(self.revision_stage + 1, len(REVISION_INTERVALS) - 1)
        else:
            return
        self.next_review_date = today + timedelta(days=interval_days)

    @property
    def next_interval_label(self) -> str:
        if not self.next_review_date:
            return ""
        days = (self.next_review_date - timezone.localdate()).days
        if days <= 0:
            return "Due today"
        if days == 1:
            return "Tomorrow"
        return f"In {days} days"

    def __str__(self) -> str:
        return f"{self.user} · {self.problem_key} ({'done' if self.solved else 'in progress'})"


class DailyActivity(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="daily_activities",
    )
    date = models.DateField(db_index=True)
    count = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ("user", "date")
        ordering = ["-date"]

    def __str__(self) -> str:
        return f"{self.user} · {self.date}: {self.count}"


class UserProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    phone = models.CharField(max_length=20, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.user.username} ({self.phone or 'no phone'})"
