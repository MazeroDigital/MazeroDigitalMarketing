"""Data models for UGC content requests and responses."""

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class Platform(str, Enum):
    INSTAGRAM = "instagram"
    TIKTOK = "tiktok"
    TWITTER = "twitter"
    LINKEDIN = "linkedin"
    FACEBOOK = "facebook"
    YOUTUBE = "youtube"


class ContentType(str, Enum):
    CAPTION = "caption"
    VIDEO_SCRIPT = "video_script"
    REVIEW = "review"
    BLOG_POST = "blog_post"
    AD_COPY = "ad_copy"
    EMAIL = "email"
    STORY_CAROUSEL = "story_carousel"


class Tone(str, Enum):
    CASUAL = "casual"
    PROFESSIONAL = "professional"
    ENTHUSIASTIC = "enthusiastic"
    WITTY = "witty"
    INSPIRATIONAL = "inspirational"
    EDGY = "edgy"
    LUXURY = "luxury"


class ContentRequest(BaseModel):
    content_type: ContentType
    platform: Platform
    tone: Tone = Tone.CASUAL
    brand_name: str = Field(..., min_length=1, max_length=200)
    product_or_service: str = Field(..., min_length=1, max_length=500)
    target_audience: str = Field(default="general audience", max_length=300)
    key_message: str = Field(default="", max_length=1000)
    additional_context: str = Field(default="", max_length=2000)
    num_variations: int = Field(default=3, ge=1, le=5)


class ContentPiece(BaseModel):
    variation: int
    content: str
    hashtags: Optional[str] = None
    hook: Optional[str] = None
    cta: Optional[str] = None


class ContentResponse(BaseModel):
    content_type: str
    platform: str
    tone: str
    pieces: list[ContentPiece]
    usage_tips: str
