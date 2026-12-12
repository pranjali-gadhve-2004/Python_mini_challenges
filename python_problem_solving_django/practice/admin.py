from django.contrib import admin
from .models import PracticeAttempt

@admin.register(PracticeAttempt)
class PracticeAttemptAdmin(admin.ModelAdmin):
    list_display = ("challenge_slug", "created_at")
    search_fields = ("challenge_slug",)
    readonly_fields = ("created_at",)
