"""System prompts and templates for UGC content generation."""

SYSTEM_PROMPT = """You are Mazero's AI UGC Content Agent — an expert at creating authentic, \
high-converting user-generated content that feels natural and relatable, not corporate or scripted.

Your content philosophy:
- UGC should feel like it was created by a real person sharing a genuine experience
- Every piece should have a clear hook, authentic voice, and subtle call-to-action
- Match the platform's native content style and character limits
- Use trending formats and language patterns appropriate to each platform
- Balance authenticity with strategic messaging

You always respond in valid JSON format matching the requested schema."""

CONTENT_TYPE_INSTRUCTIONS = {
    "caption": """Generate social media captions that feel like organic posts from real users.
Include:
- An attention-grabbing opening line (the hook)
- Authentic storytelling or personal experience angle
- Natural product/service mention woven into the narrative
- Relevant hashtags (5-15 depending on platform)
- A soft call-to-action that doesn't feel salesy

Platform-specific guidelines:
- Instagram: Up to 2200 chars, use line breaks for readability, 20-30 hashtags okay
- TikTok: Short and punchy, 150 chars ideal, trending hashtags
- Twitter/X: Under 280 chars, concise and shareable
- LinkedIn: Professional but personal, 1300 chars ideal, minimal hashtags
- Facebook: Conversational, 40-80 chars for best engagement""",

    "video_script": """Create video scripts that feel like natural, unscripted content.
Include:
- Hook (first 3 seconds to stop the scroll)
- Setup (relatable problem or situation)
- Body (the experience/discovery/transformation)
- Payoff (the result or recommendation)
- CTA (natural next step)

Format each script with:
- [HOOK] - Opening visual/spoken line
- [SCENE] - Visual direction
- [DIALOGUE] - What to say (conversational, not scripted-sounding)
- [TEXT OVERLAY] - On-screen text suggestions
- [CTA] - Closing action

Platform-specific:
- TikTok/Reels: 15-60 seconds, fast-paced, trend-aware
- YouTube Shorts: 30-60 seconds, slightly more structured
- YouTube: Can be longer form, more detailed""",

    "review": """Write product/service reviews that read like genuine customer experiences.
Include:
- Specific details that show real usage
- Before/after or problem/solution narrative
- Honest tone with minor, believable caveats
- Star rating recommendation
- Who would benefit most from this product/service

Make it feel like a real person wrote this, not a marketing team.""",

    "blog_post": """Create blog-style content that blends personal experience with value.
Include:
- Compelling headline
- Personal hook/story opening
- Useful information or tips
- Natural product/service integration
- Conclusion with takeaway

Format with proper headings, short paragraphs, and scannable structure.""",

    "ad_copy": """Write ad copy that looks and feels like organic UGC, not traditional advertising.
Include:
- Native-feeling headline
- Problem/agitation/solution framework
- Social proof elements (how to reference community/others)
- Clear but natural CTA
- Multiple angle variations (emotional, logical, social proof)

The goal is ads that blend into the feed and feel like recommendations from friends.""",

    "email": """Create email marketing content with a personal, UGC-inspired feel.
Include:
- Subject line (multiple options)
- Preview text
- Opening that feels personal, not corporate
- Body that tells a story or shares value
- CTA that feels like a friendly suggestion

Keep it conversational, like an email from a friend who discovered something great.""",

    "story_carousel": """Design Instagram/Facebook Story or Carousel content plans.
Include:
- Slide-by-slide breakdown (5-10 slides for carousel, 3-7 for stories)
- Text overlay for each slide
- Visual direction/suggestion for each slide
- Swipe-up or link CTA
- Overall narrative arc

Each slide should be compelling enough to drive the next swipe.""",
}

PLATFORM_CONTEXT = {
    "instagram": "Instagram users value aesthetics, storytelling, and community. Reels and carousels get highest reach. Use relevant hashtags and encourage saves/shares.",
    "tiktok": "TikTok thrives on trends, authenticity, and quick hooks. Use trending sounds references, stitch/duet formats, and raw/unpolished energy. First 3 seconds are everything.",
    "twitter": "Twitter/X is about sharp takes, threads for depth, and conversation starters. Be concise, witty, and quotable. Engagement bait works when done tastefully.",
    "linkedin": "LinkedIn rewards professional storytelling, industry insights, and vulnerable leadership moments. First line is the hook. Use line breaks generously.",
    "facebook": "Facebook content should feel shareable and community-oriented. Groups and comments drive reach. Slightly older demographic, value-driven content.",
    "youtube": "YouTube values watch time, strong thumbnails/titles, and SEO. Descriptions matter. Community posts for engagement. Shorts for discovery.",
}

TONE_INSTRUCTIONS = {
    "casual": "Write like you're texting a friend about something cool you found. Relaxed, genuine, maybe a little slang.",
    "professional": "Polished but still human. Think thought leader sharing a genuine recommendation, not a press release.",
    "enthusiastic": "High energy and excitement! Lots of emphasis, genuine amazement, like someone who just discovered their new favorite thing.",
    "witty": "Clever, self-aware, maybe a touch sarcastic. The kind of content people screenshot and share because it's funny AND true.",
    "inspirational": "Motivational and uplifting. Share transformation stories, progress moments, and aspirational lifestyle integration.",
    "edgy": "Bold, unapologetic, pattern-interrupting. Push boundaries while staying brand-safe. The 'I said what I said' energy.",
    "luxury": "Elevated, refined, aspirational. Think quiet luxury meets genuine appreciation. Understated confidence, premium feel.",
}


def build_generation_prompt(
    content_type: str,
    platform: str,
    tone: str,
    brand_name: str,
    product_or_service: str,
    target_audience: str,
    key_message: str,
    additional_context: str,
    num_variations: int,
) -> str:
    """Build the full generation prompt from request parameters."""
    content_instructions = CONTENT_TYPE_INSTRUCTIONS.get(content_type, "")
    platform_info = PLATFORM_CONTEXT.get(platform, "")
    tone_guide = TONE_INSTRUCTIONS.get(tone, "")

    prompt = f"""Generate {num_variations} variations of UGC {content_type.replace('_', ' ')} content.

**Brand:** {brand_name}
**Product/Service:** {product_or_service}
**Platform:** {platform}
**Target Audience:** {target_audience}
**Tone:** {tone}
{f"**Key Message:** {key_message}" if key_message else ""}
{f"**Additional Context:** {additional_context}" if additional_context else ""}

## Content Type Guidelines
{content_instructions}

## Platform Context
{platform_info}

## Tone Direction
{tone_guide}

## Output Format
Respond in this exact JSON structure:
{{
  "pieces": [
    {{
      "variation": 1,
      "content": "The main content text",
      "hashtags": "#relevant #hashtags #here",
      "hook": "The opening hook or attention grabber",
      "cta": "The call-to-action"
    }}
  ],
  "usage_tips": "Brief tips on how to best use this content for maximum impact"
}}

Generate exactly {num_variations} variations in the "pieces" array. Each variation should take a \
different creative angle while maintaining the brand voice and key message. Make every piece feel \
authentically human-created."""

    return prompt
