from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from .routes import router
from .database import engine
from .models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="YouTube Summarizer API",
    description="API que resume vídeos do YouTube usando IA (Groq + LLaMA)",
    version="1.0.0"
)

templates = Jinja2Templates(directory="app/templates")

app.include_router(router)

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(request, "index.html")