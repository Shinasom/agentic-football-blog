import logging
from typing import Optional
from django.conf import settings

logger = logging.getLogger(__name__)


class GeminiService:
    """Service for interacting with Google's Gemini API"""

    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        if not self.api_key:
            logger.warning("GEMINI_API_KEY not configured")

    def generate_content(self, prompt: str, temperature: float = 0.7) -> Optional[str]:
        """
        Generate content using Gemini API

        Args:
            prompt: The prompt to send to the API
            temperature: Controls randomness (0.0 to 1.0)

        Returns:
            Generated text or None if error
        """
        if not self.api_key:
            logger.error("Cannot generate content: API key not configured")
            return None

        try:
            import google.generativeai as genai

            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel('gemini-pro')

            response = model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=2048,
                )
            )

            if response.text:
                logger.info("Successfully generated content")
                return response.text
            else:
                logger.error("No text in response")
                return None

        except ImportError:
            logger.error("google-generativeai package not installed")
            return None
        except Exception as e:
            logger.error(f"Error generating content: {str(e)}")
            return None

    def is_configured(self) -> bool:
        """Check if the service is properly configured"""
        return bool(self.api_key)
