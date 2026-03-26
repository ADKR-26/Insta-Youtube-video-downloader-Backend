import pytest
from app.downloader import InstagramDownloader

def test_download_invalid_url():
    downloader = InstagramDownloader()
    result = downloader.download("invalid_url")
    assert result is None