from django.contrib import admin
from django.utils.html import format_html
from .models import Post, GenerationLog


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Admin interface for Post model"""

    list_display = [
        'title',
        'article_type',
        'teams',
        'score',
        'status_badge',
        'published_at',
        'created_at',
    ]

    list_filter = [
        'article_type',
        'is_published',
        'is_generated',
        'created_at',
    ]

    search_fields = [
        'title',
        'content',
        'teams',
    ]

    readonly_fields = [
        'created_at',
        'published_at',
    ]

    fieldsets = (
        ('Article Information', {
            'fields': ('title', 'article_type', 'content')
        }),
        ('Match Details', {
            'fields': ('teams', 'score', 'match_date'),
            'description': 'Optional match-specific information'
        }),
        ('Publishing', {
            'fields': ('is_published', 'is_generated', 'published_at', 'created_at')
        }),
    )

    actions = ['publish_posts', 'unpublish_posts']

    def status_badge(self, obj):
        """Display a colored badge for publish status"""
        if obj.is_published:
            color = 'green'
            text = 'Published'
        else:
            color = 'orange'
            text = 'Draft'

        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; '
            'border-radius: 3px;">{}</span>',
            color,
            text
        )
    status_badge.short_description = 'Status'

    def publish_posts(self, request, queryset):
        """Action to publish selected posts"""
        count = 0
        for post in queryset:
            if not post.is_published:
                post.publish()
                count += 1

        self.message_user(
            request,
            f'{count} post(s) published successfully.'
        )
    publish_posts.short_description = 'Publish selected posts'

    def unpublish_posts(self, request, queryset):
        """Action to unpublish selected posts"""
        count = 0
        for post in queryset:
            if post.is_published:
                post.unpublish()
                count += 1

        self.message_user(
            request,
            f'{count} post(s) unpublished successfully.'
        )
    unpublish_posts.short_description = 'Unpublish selected posts'


@admin.register(GenerationLog)
class GenerationLogAdmin(admin.ModelAdmin):
    """Admin interface for GenerationLog model"""

    list_display = [
        'id',
        'article_type',
        'status_badge',
        'post_link',
        'created_at',
    ]

    list_filter = [
        'status',
        'article_type',
        'created_at',
    ]

    readonly_fields = [
        'post',
        'article_type',
        'status',
        'error_message',
        'created_at',
        'prompt_used',
    ]

    fieldsets = (
        ('Generation Info', {
            'fields': ('article_type', 'status', 'post', 'created_at')
        }),
        ('Details', {
            'fields': ('prompt_used', 'error_message'),
        }),
    )

    def has_add_permission(self, request):
        """Prevent manual creation of logs"""
        return False

    def has_delete_permission(self, request, obj=None):
        """Prevent deletion of logs"""
        return False

    def status_badge(self, obj):
        """Display a colored badge for generation status"""
        colors = {
            'SUCCESS': 'green',
            'FAILED': 'red',
            'PENDING': 'orange',
        }
        color = colors.get(obj.status, 'gray')

        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; '
            'border-radius: 3px;">{}</span>',
            color,
            obj.status
        )
    status_badge.short_description = 'Status'

    def post_link(self, obj):
        """Display link to the generated post"""
        if obj.post:
            return format_html(
                '<a href="/admin/blog/post/{}/change/">{}</a>',
                obj.post.id,
                obj.post.title
            )
        return '-'
    post_link.short_description = 'Post'


# Customize admin site header
admin.site.site_header = 'Agentic Football Blog Administration'
admin.site.site_title = 'Football Blog Admin'
admin.site.index_title = 'Welcome to the Football Blog Admin Panel'
