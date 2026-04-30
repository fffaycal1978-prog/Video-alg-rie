from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from pathlib import Path
import uuid
from app.ai import analyze_script
from app.tts import create_voiceover
from app.video import create_video

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

app = FastAPI(title="VideoForge API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # MVP. À sécuriser plus tard avec ton domaine.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class GenerateRequest(BaseModel):
    script: str = Field(..., min_length=10)
    ratio: str = "9:16"
    language: str = "fr"

@app.get("/")
def root():
    return {"status": "ok", "name": "VideoForge API"}

@app.post("/generate")
async def generate(req: GenerateRequest):
    job_id = str(uuid.uuid4())[:8]
    job_dir = OUTPUT_DIR / job_id
    job_dir.mkdir(parents=True, exist_ok=True)

    try:
        analysis = analyze_script(req.script, req.language)
        audio_path = await create_voiceover(req.script, job_dir, req.language)
        video_path = create_video(analysis["scenes"], audio_path, job_dir, req.ratio)
        return {
            "success": True,
            "job_id": job_id,
            "analysis": analysis,
            "download_url": f"/download/{job_id}",
            "file_name": "videoforge_output.mp4"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/download/{job_id}")
def download(job_id: str):
    file_path = OUTPUT_DIR / job_id / "final.mp4"
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Vidéo introuvable")
    return FileResponse(
        file_path,
        media_type="video/mp4",
        filename="videoforge_output.mp4"
    )
