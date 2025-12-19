import yt_dlp

def get_reel_link(url):
    # These options tell yt-dlp to find the link without downloading the whole video
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'format': 'best',
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        }
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            # extract_info gets the metadata (title, link, etc.)
            info = ydl.extract_info(url, download=False)
            return {
                "download_url": info.get('url'),
                "title": info.get('title', 'Instagram Video')
            }
        except Exception as e:
            return {"error": str(e)}