from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import yt_dlp
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class VideoRequest(BaseModel):
    url: str

@app.get("/")
def home():
    return {
        "success": True,
        "message": "Video Downloader Backend is online"
    }

@app.get("/health")
def health():
    return {"success": True, "status": "healthy"}

@app.post("/api/download")
def download_video(data: VideoRequest):
    if not data.url.startswith(("https://www.facebook.com/", "https://facebook.com/", "https://www.instagram.com/", "https://instagram.com/")):
        return {"success": False, "message": "Unsupported URL"}

    return {
        "success": True,
        "message": "Backend received the video URL",
        "url": data.url,
        "download_ready": False
    }
