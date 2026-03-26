import os
import tempfile
import yt_dlp
from typing import Optional, Any
from dotenv import load_dotenv

load_dotenv()


class InstagramDownloader:
    def __init__(self, download_dir: Optional[str] = None):
        self.download_dir = download_dir or tempfile.gettempdir()
        if not os.path.exists(self.download_dir):
            os.makedirs(self.download_dir)

    def download(self, url: str) -> Optional[str]:
        # ydl_opts configuring default options
        ydl_opts: dict[str, Any] = {
            'outtmpl': os.path.join(self.download_dir, '%(extractor)s_%(id)s.%(ext)s'),
            'format': 'best[ext=mp4]/best',
            'quiet': True,
            'no_warnings': True,
        }
        
        # If username and password are provided in .env, use them:
        ig_username = os.getenv("IG_USERNAME")
        ig_password = os.getenv("IG_PASSWORD")
        browser = os.getenv("BROWSER_FOR_COOKIES")
        cookie_file = os.getenv("COOKIE_FILE")
        ig_cookies_text = os.getenv("IG_COOKIES_TEXT")

        if ig_cookies_text:
             cookie_path = os.path.join(tempfile.gettempdir(), 'ig_cookies.txt')
             with open(cookie_path, 'w') as f:
                 f.write(ig_cookies_text.replace('\\n', '\n'))
             ydl_opts['cookiefile'] = cookie_path
        elif "instagram.com" in url.lower():
            # Only apply Instagram credentials if the url is for Instagram
            if ig_username and ig_password:
                ydl_opts['username'] = ig_username
                ydl_opts['password'] = ig_password
            elif cookie_file:
                ydl_opts['cookiefile'] = cookie_file
            elif browser:
                ydl_opts['cookiesfrombrowser'] = (browser,)
        else:
            # For YouTube, FB, etc., we can still use cookies if provided, but we skip IG username/password
            if cookie_file:
                ydl_opts['cookiefile'] = cookie_file
            elif browser:
                ydl_opts['cookiesfrombrowser'] = (browser,)
        # No else fallback: try to download anonymously if no credentials/cookies are provided.

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info_dict = ydl.extract_info(url, download=True)
                if info_dict:
                    return ydl.prepare_filename(info_dict)
        except Exception as e:
            print(f"Error downloading {url}: {e}")
            return None
        
        return None
