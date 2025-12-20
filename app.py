from flask import Flask, render_template, request, jsonify, Response
from downloader import get_reel_link
import requests

app = Flask(__name__, static_folder='static')

@app.route('/')
def index():
    return render_template('index.html')

# NEW: Proxy route to fix broken thumbnails
@app.route('/proxy_image')
def proxy_image():
    url = request.args.get('url')
    if not url:
        return "Missing URL", 400
    try:
        # Fetches the image on behalf of the user to bypass hotlink blocks
        resp = requests.get(url, stream=True, timeout=10)
        return Response(resp.content, content_type=resp.headers['content-type'])
    except Exception as e:
        return str(e), 500

@app.route('/download', methods=['POST'])
def download():
    data = request.json
    video_url = data.get('url')
    if not video_url:
        return jsonify({"success": False, "error": "URL missing"}), 400
    
    result = get_reel_link(video_url)
    
    # Update the thumbnail URL to use our new proxy route
    if result.get('success') and result.get('thumbnail'):
        original_thumb = result['thumbnail']
        result['thumbnail'] = f"/proxy_image?url={original_thumb}"
        
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)