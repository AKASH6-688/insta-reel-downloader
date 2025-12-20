import yt_dlp

def get_reel_link(url):
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Extract metadata without downloading the actual file
            info = ydl.extract_info(url, download=False)
            
            # Get captions/title or default to "instagram_video"
            raw_title = info.get('title', 'instagram_video')
            clean_title = (raw_title[:30] + '...') if len(raw_title) > 30 else raw_title
            
            # Extract video formats and sort by quality
            formats = []
            for f in info.get('formats', []):
                # We only want formats that have both video and audio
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
                "formats": formats[::-1] # Show highest quality first
            }
    except Exception as e:
        return {"success": False, "error": str(e)}