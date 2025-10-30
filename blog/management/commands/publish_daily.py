"""
Management command to run the daily publishing workflow
Usage: python manage.py publish_daily

This command should be scheduled to run daily at 10 PM IST
"""
import logging
from django.core.management.base import BaseCommand
from blog.services import ArticleGenerator

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Generate and publish the daily football article'

    def handle(self, *args, **options):
        self.stdout.write('=' * 60)
        self.stdout.write('DAILY PUBLISHING WORKFLOW')
        self.stdout.write('=' * 60)

        # Generate article
        self.stdout.write('\nStep 1: Generating article...')
        generator = ArticleGenerator()
        post = generator.generate_daily_article()

        if not post:
            self.stdout.write(self.style.ERROR(
                '\nFailed to generate article. Publishing aborted.'
            ))
            logger.error('Daily publishing failed: article generation error')
            return 1

        self.stdout.write(self.style.SUCCESS(
            f'\nArticle generated: "{post.title}"'
        ))

        # Publish article
        self.stdout.write('\nStep 2: Publishing article...')
        post.publish()

        self.stdout.write(self.style.SUCCESS(
            f'\nArticle published successfully at {post.published_at}'
        ))

        # Summary
        self.stdout.write('\n' + '=' * 60)
        self.stdout.write('PUBLISHING SUMMARY')
        self.stdout.write('=' * 60)
        self.stdout.write(f'Title: {post.title}')
        self.stdout.write(f'Type: {post.get_article_type_display()}')
        if post.teams:
            self.stdout.write(f'Teams: {post.teams}')
        if post.score:
            self.stdout.write(f'Score: {post.score}')
        self.stdout.write(f'Published: {post.published_at}')
        self.stdout.write(f'Word count: {len(post.content.split())}')
        self.stdout.write('=' * 60)

        logger.info(f'Daily publishing completed successfully: {post.title}')
