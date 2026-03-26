# Instagram Video Downloader Backend

A production-ready API for downloading Instagram videos using yt-dlp.

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the server: `uvicorn app.api:app --reload`

## API Endpoints

- `POST /download`: Download a video from Instagram URL
- `GET /health`: Health check

## Usage

Send a POST request to `/download` with JSON body: `{"url": "https://www.instagram.com/..."}`