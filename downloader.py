import yt_dlp
import os

def get_reel_link(url):
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        # Mimics a real browser to help avoid "403 Forbidden" errors
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Extract metadata
            info = ydl.extract_info(url, download=False)
            
            raw_title = info.get('title', 'instagram_video')
            # Shorten captions for the title
            clean_title = (raw_title[:30] + '...') if len(raw_title) > 30 else raw_title
            
            video_list = []
            audio_list = []
            
            # Sort formats into Video and Audio categories
            for f in info.get('formats', []):
                # Video: Must have both video and audio tracks
                if f.get('vcodec') != 'none' and f.get('acodec') != 'none':
                    video_list.append({
                        'quality': f.get('format_note', 'HD'),
                        'ext': f.get('ext', 'mp4'),
                        'url': f.get('url')
                    })
                # Audio: Only has audio tracks
                elif f.get('vcodec') == 'none' and f.get('acodec') != 'none':
                    audio_list.append({
                        'quality': f.get('abr', 128),
                        'ext': 'mp3',
                        'url': f.get('url')
                    })

            # If no pure audio found, use the best video stream as fallback
            if not audio_list and video_list:
                audio_list.append({'quality': '128', 'ext': 'mp3', 'url': video_list[0]['url']})

            return {
                "success": True,
                "title": clean_title,
                "thumbnail": info.get('thumbnail'),
                "video": video_list[::-1], # Best quality first
                "audio": audio_list[::-1],
                "cover": info.get('thumbnail')
            }
    except Exception as e:
        return {"success": False, "error": str(e)}