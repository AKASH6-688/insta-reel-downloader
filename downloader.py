import yt_dlp

def get_reel_link(url):
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'socket_timeout': 10, # Prevents the server from hanging
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36', # Mimics a real browser
        'nocheckcertificate': True,
        'geo_bypass': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Extract metadata
            info = ydl.extract_info(url, download=False)
            
            raw_title = info.get('title', 'instagram_video')
            clean_title = (raw_title[:30] + '...') if len(raw_title) > 30 else raw_title
            
            formats = []
            for f in info.get('formats', []):
                # Ensure we get formats with both video and audio
                if f.get('vcodec') != 'none' and f.get('acodec') != 'none':
                    formats.append({
                        'quality': f.get('format_note', 'HD'),
                        'ext': f.get('ext', 'mp4'),
                        'url': f.get('url')
                    })

            return {
                "success": True,
                "title": clean_title,
                "thumbnail": info.get('thumbnail'),
                "formats": formats[::-1] # Highest quality first
            }
    except Exception as e:
        # If it still fails, we send the specific error back to the UI
        return {"success": False, "error": str(e)}