@echo off
echo Starting the Instagram Video Downloader API...
call .venv\Scripts\activate.bat
uvicorn app.api:app --reload
