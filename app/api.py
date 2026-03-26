import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .downloader import InstagramDownloader
import asyncio

app = FastAPI(title="Instagram Video Downloader API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (you can restrict this to your frontend URL later)
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods
    allow_headers=["*"],  # Allow all headers
)

class DownloadRequest(BaseModel):
    url: str

downloader = InstagramDownloader()

@app.post("/download")
async def download_video(request: DownloadRequest):
    if not request.url.startswith("http"):
        raise HTTPException(status_code=400, detail="Invalid URL")
    
    # Run download in a thread to avoid blocking
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(None, downloader.download, request.url)
    
    if result:
        # Return the actual file to the user
        return FileResponse(path=result, media_type='video/mp4', filename=os.path.basename(result))
    else:
        raise HTTPException(status_code=500, detail="Download failed")

@app.get("/health")
async def health_check():
    return {"status": "ok"}