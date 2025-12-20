import yt_dlp
import os
import time
import random

def get_reel_link(url):
    # Add a random delay (1-3s) to mimic human behavior
    time.sleep(random.uniform(1.0, 3.0))

    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36',
        'socket_timeout': 10,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            
            raw_title = info.get('title', 'instagram_video')
            clean_title = (raw_title[:30] + '...') if len(raw_title) > 30 else raw_title
            
            video_list = []
            audio_list = []
            
            for f in info.get('formats', []):
                if f.get('vcodec') != 'none' and f.get('acodec') != 'none':
                    video_list.append({
                        'quality': f.get('format_note', 'HD'),
                        'ext': f.get('ext', 'mp4'),
                        'url': f.get('url')
                    })
                elif f.get('vcodec') == 'none' and f.get('acodec') != 'none':
                    audio_list.append({
                        'quality': f.get('abr', 128),
                        'ext': 'mp3',
                        'url': f.get('url')
                    })

            if not audio_list and video_list:
                audio_list.append({'quality': '128', 'ext': 'mp3', 'url': video_list[0]['url']})

            return {
                "success": True,
                "title": clean_title,
                "thumbnail": info.get('thumbnail'),
                "video": video_list[::-1],
                "audio": audio_list[::-1],
                "cover": info.get('thumbnail')
            }
    except Exception as e:
        return {"success": False, "error": str(e)}