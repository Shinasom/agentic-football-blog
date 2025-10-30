"""
Management command to generate a daily article
Usage: python manage.py generate_article
"""
import logging
from django.core.management.base import BaseCommand
from blog.services import ArticleGenerator

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Generate a daily football article using AI'

    def add_arguments(self, parser):
        parser.add_argument(
            '--publish',
            action='store_true',
            help='Automatically publish the generated article',
        )

    def handle(self, *args, **options):
        self.stdout.write('Starting article generation...')

        generator = ArticleGenerator()
        post = generator.generate_daily_article()

        if post:
            self.stdout.write(self.style.SUCCESS(
                f'Successfully generated article: "{post.title}"'
            ))

            if options['publish']:
                post.publish()
                self.stdout.write(self.style.SUCCESS(
                    f'Article published at {post.published_at}'
                ))
            else:
                self.stdout.write(self.style.WARNING(
                    'Article created but not published. Use --publish flag to auto-publish.'
                ))
        else:
            self.stdout.write(self.style.ERROR(
                'Failed to generate article. Check logs for details.'
            ))
            return 1
