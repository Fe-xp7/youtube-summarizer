from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from .summarizer import get_transcript, summarize
from .database import get_db
from .models import Summary
import re

router = APIRouter()

class VideoRequest(BaseModel):
    video_id: str

def extract_video_id(video_input: str) -> str:
    patterns = [
        r"(?:v=)([a-zA-Z0-9_-]{11})",
        r"(?:youtu\.be/)([a-zA-Z0-9_-]{11})",
        r"(?:embed/)([a-zA-Z0-9_-]{11})"
    ]
    for pattern in patterns:
        match = re.search(pattern, video_input)
        if match:
            return match.group(1)
    return video_input.strip()

@router.post("/summarize")
def summarize_video(request: VideoRequest, db: Session = Depends(get_db)):
    try:
        video_id = extract_video_id(request.video_id)
        transcript = get_transcript(video_id)
        if not transcript:
            raise HTTPException(status_code=404, detail="Transcrição não encontrada para este vídeo")
        summary_text = summarize(transcript)

        summary = Summary(video_id=video_id, summary=summary_text)
        db.add(summary)
        db.commit()
        db.refresh(summary)

        return {
            "video_id": video_id,
            "summary": summary_text
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/history")
def get_history(db: Session = Depends(get_db)):
    summaries = db.query(Summary).order_by(Summary.created_at.desc()).all()
    return [
        {
            "id": s.id,
            "video_id": s.video_id,
            "summary": s.summary,
            "created_at": s.created_at
        }
        for s in summaries
    ]