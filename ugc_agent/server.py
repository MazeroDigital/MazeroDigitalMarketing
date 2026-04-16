"""FastAPI server for the Mazero UGC Content Agent."""

import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from .agent import UGCAgent
from .models import ContentRequest, ContentResponse, ContentType, Platform, Tone

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Mazero UGC Content Agent",
    description="AI-powered UGC content generation for digital marketing",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

agent: UGCAgent | None = None


def get_agent() -> UGCAgent:
    global agent
    if agent is None:
        agent = UGCAgent()
    return agent


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Serve the main UI."""
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/api/generate", response_model=ContentResponse)
async def generate_content(request: ContentRequest):
    """Generate UGC content based on the request parameters."""
    try:
        ugc_agent = get_agent()
        result = await ugc_agent.generate(request)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.exception("Content generation failed")
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")


@app.get("/api/options")
async def get_options():
    """Return available content types, platforms, and tones."""
    return {
        "content_types": [
            {"value": ct.value, "label": ct.value.replace("_", " ").title()}
            for ct in ContentType
        ],
        "platforms": [
            {"value": p.value, "label": p.value.title()} for p in Platform
        ],
        "tones": [
            {"value": t.value, "label": t.value.title()} for t in Tone
        ],
    }


@app.get("/health")
async def health():
    return {"status": "ok"}
