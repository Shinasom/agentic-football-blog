from django.db import models
from django.utils import timezone


class ArticleType(models.TextChoices):
    """Enum for different types of articles"""
    MATCH_RECAP = 'RECAP', 'Match Recap'
    MATCH_PREVIEW = 'PREVIEW', 'Match Preview'
    REST_DAY = 'REST', 'Rest Day Commentary'


class Post(models.Model):
    """Model representing a blog post"""
    title = models.CharField(max_length=255)
    content = models.TextField()
    article_type = models.CharField(
        max_length=10,
        choices=ArticleType.choices,
        default=ArticleType.MATCH_RECAP
    )
    created_at = models.DateTimeField(auto_now_add=True)
    published_at = models.DateTimeField(null=True, blank=True)
    is_published = models.BooleanField(default=False)
    is_generated = models.BooleanField(default=True)

    # Metadata
    match_date = models.DateField(null=True, blank=True)
    teams = models.CharField(max_length=255, blank=True, help_text="e.g., 'Team A vs Team B'")
    score = models.CharField(max_length=50, blank=True, help_text="e.g., '2-1'")

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['is_published', '-published_at']),
        ]

    def __str__(self):
        return f"{self.title} ({self.get_article_type_display()})"

    def publish(self):
        """Publish the post"""
        self.is_published = True
        self.published_at = timezone.now()
        self.save()

    def unpublish(self):
        """Unpublish the post"""
        self.is_published = False
        self.published_at = None
        self.save()


class GenerationLog(models.Model):
    """Log of article generation attempts"""
    post = models.ForeignKey(Post, on_delete=models.CASCADE, null=True, blank=True, related_name='generation_logs')
    article_type = models.CharField(max_length=10, choices=ArticleType.choices)
    status = models.CharField(
        max_length=20,
        choices=[
            ('SUCCESS', 'Success'),
            ('FAILED', 'Failed'),
            ('PENDING', 'Pending'),
        ],
        default='PENDING'
    )
    error_message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    prompt_used = models.TextField(blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Generation {self.id} - {self.status} ({self.created_at.strftime('%Y-%m-%d %H:%M')})"
