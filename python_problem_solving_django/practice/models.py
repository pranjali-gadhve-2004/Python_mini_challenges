from django.db import models

class PracticeAttempt(models.Model):
    challenge_slug = models.SlugField(max_length=60)
    input_text = models.TextField()
    output_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.challenge_slug} - {self.created_at:%Y-%m-%d %H:%M}"
