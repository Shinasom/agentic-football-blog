import logging
from typing import Optional, Dict
from ..models import Post, ArticleType, GenerationLog
from .gemini_service import GeminiService
from .day_classifier import DayClassifier

logger = logging.getLogger(__name__)


class ArticleGenerator:
    """Service for generating blog articles"""

    def __init__(self):
        self.gemini = GeminiService()
        self.classifier = DayClassifier()

    def generate_daily_article(self) -> Optional[Post]:
        """
        Generate today's article based on classification

        Returns:
            Created Post object or None if generation failed
        """
        if not self.gemini.is_configured():
            logger.error("Gemini API not configured, cannot generate article")
            return None

        # Classify what type of article to write
        article_type, context = self.classifier.classify_today()

        # Generate the article
        return self.generate_article(article_type, context)

    def generate_article(self, article_type: ArticleType, context: Dict) -> Optional[Post]:
        """
        Generate an article of a specific type

        Args:
            article_type: Type of article to generate
            context: Context information for the article

        Returns:
            Created Post object or None if generation failed
        """
        log = GenerationLog.objects.create(
            article_type=article_type,
            status='PENDING'
        )

        try:
            # Build the prompt
            prompt = self._build_prompt(article_type, context)
            log.prompt_used = prompt
            log.save()

            # Generate title
            title = self._generate_title(article_type, context)

            # Generate content
            content = self.gemini.generate_content(prompt)

            if not content:
                raise Exception("Failed to generate content from Gemini API")

            # Create the post
            post = Post.objects.create(
                title=title,
                content=content,
                article_type=article_type,
                teams=context.get('teams', ''),
                score=context.get('score', ''),
                match_date=context.get('match_date'),
                is_generated=True,
            )

            # Update log
            log.post = post
            log.status = 'SUCCESS'
            log.save()

            logger.info(f"Successfully generated article: {post.title}")
            return post

        except Exception as e:
            error_msg = f"Failed to generate article: {str(e)}"
            logger.error(error_msg)
            log.status = 'FAILED'
            log.error_message = error_msg
            log.save()
            return None

    def _build_prompt(self, article_type: ArticleType, context: Dict) -> str:
        """Build the prompt for the AI based on article type and context"""

        base_instructions = (
            "You are a professional football journalist writing for a popular blog. "
            "Write an engaging, informative article that captures the excitement of the sport. "
            "Use vivid language and provide insightful analysis. "
            "The article should be between 300-500 words."
        )

        if article_type == ArticleType.MATCH_RECAP:
            prompt = f"""{base_instructions}

Write a match recap for the following game:
Teams: {context.get('teams', 'Unknown teams')}
Score: {context.get('score', 'Unknown score')}
Date: {context.get('match_date', 'Today')}

Include:
- An exciting opening that captures the drama of the match
- Key moments and turning points
- Player performances and standout moments
- Tactical analysis
- What this result means for both teams

Make it engaging and informative for football fans."""

        elif article_type == ArticleType.MATCH_PREVIEW:
            prompt = f"""{base_instructions}

Write a match preview for the upcoming game:
Teams: {context.get('teams', 'Unknown teams')}
Match Date: {context.get('match_date', 'Tomorrow')}

Include:
- Build anticipation for the match
- Recent form of both teams
- Key players to watch
- Tactical matchups
- Predictions and what to expect
- Historical context if relevant

Make it exciting and get readers pumped for the match."""

        else:  # REST_DAY
            prompt = f"""{base_instructions}

It's a rest day in the football calendar. Write an interesting football article about one of these topics:
- Transfer rumors and news
- Tactical analysis of recent trends
- Historical football moments
- Player spotlight or profile
- League standings analysis
- Upcoming fixtures preview

Choose an engaging topic and write a thoughtful piece that keeps football fans entertained even without live matches."""

        return prompt

    def _generate_title(self, article_type: ArticleType, context: Dict) -> str:
        """Generate an appropriate title for the article"""

        if article_type == ArticleType.MATCH_RECAP:
            teams = context.get('teams', 'Match')
            score = context.get('score', '')
            if score:
                return f"{teams}: {score} - Match Recap"
            return f"{teams} - Match Recap"

        elif article_type == ArticleType.MATCH_PREVIEW:
            teams = context.get('teams', 'Upcoming Match')
            return f"Match Preview: {teams}"

        else:  # REST_DAY
            return "Football Commentary: Latest News and Analysis"
