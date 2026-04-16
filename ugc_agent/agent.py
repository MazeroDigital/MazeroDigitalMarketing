"""Core UGC Content Agent powered by Claude."""

import json
import logging

import anthropic

from .config import ANTHROPIC_API_KEY, CLAUDE_MODEL, MAX_TOKENS
from .models import ContentPiece, ContentRequest, ContentResponse
from .prompts import SYSTEM_PROMPT, build_generation_prompt

logger = logging.getLogger(__name__)


class UGCAgent:
    """AI agent that generates authentic UGC content using Claude."""

    def __init__(self, api_key: str | None = None):
        key = api_key or ANTHROPIC_API_KEY
        if not key:
            raise ValueError(
                "ANTHROPIC_API_KEY is required. Set it in your .env file or pass it directly."
            )
        self.client = anthropic.Anthropic(api_key=key)
        self.model = CLAUDE_MODEL
        self.max_tokens = MAX_TOKENS

    async def generate(self, request: ContentRequest) -> ContentResponse:
        """Generate UGC content based on the request parameters."""
        prompt = build_generation_prompt(
            content_type=request.content_type.value,
            platform=request.platform.value,
            tone=request.tone.value,
            brand_name=request.brand_name,
            product_or_service=request.product_or_service,
            target_audience=request.target_audience,
            key_message=request.key_message,
            additional_context=request.additional_context,
            num_variations=request.num_variations,
        )

        logger.info(
            "Generating %s for %s on %s",
            request.content_type.value,
            request.brand_name,
            request.platform.value,
        )

        message = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}],
        )

        response_text = message.content[0].text
        parsed = self._parse_response(response_text)

        return ContentResponse(
            content_type=request.content_type.value,
            platform=request.platform.value,
            tone=request.tone.value,
            pieces=[ContentPiece(**piece) for piece in parsed["pieces"]],
            usage_tips=parsed.get("usage_tips", ""),
        )

    def _parse_response(self, text: str) -> dict:
        """Parse the JSON response from Claude, handling markdown fences."""
        cleaned = text.strip()
        if cleaned.startswith("```"):
            first_newline = cleaned.index("\n")
            cleaned = cleaned[first_newline + 1 :]
        if cleaned.endswith("```"):
            cleaned = cleaned[: cleaned.rfind("```")]
        return json.loads(cleaned.strip())
