import yt_dlp
import time
import random

def get_reel_link(url):
    time.sleep(random.uniform(1.0, 3.0))
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36',
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            
            # Extracting the caption/description
            caption = info.get('description') or info.get('title') or "No caption available."
            
            video_list = []
            audio_list = []
            for f in info.get('formats', []):
                if f.get('vcodec') != 'none' and f.get('acodec') != 'none':
                    video_list.append({'quality': f.get('format_note', 'HD'), 'ext': f.get('ext', 'mp4'), 'url': f.get('url')})
                elif f.get('vcodec') == 'none' and f.get('acodec') != 'none':
                    audio_list.append({'quality': f.get('abr', 128), 'ext': 'mp3', 'url': f.get('url')})

            return {
                "success": True,
                "title": (info.get('title')[:30] + '...') if info.get('title') else "Reel",
                "caption": caption, # Sent to frontend
                "thumbnail": info.get('thumbnail'),
                "video": video_list[::-1],
                "audio": audio_list[::-1]
            }
    except Exception as e:
        return {"success": False, "error": str(e)}