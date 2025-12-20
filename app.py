from flask import Flask, render_template, request, jsonify, Response
from downloader import get_reel_link
import requests

app = Flask(__name__, static_folder='static')

@app.route('/')
def index():
    return render_template('index.html')

# Improved Proxy to handle thumbnail loading without crashing
@app.route('/proxy_image')
def proxy_image():
    url = request.args.get('url')
    if not url:
        return "Missing URL", 400
    try:
        # Mimic a browser to prevent Instagram from blocking the proxy request
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36'
        }
        resp = requests.get(url, headers=headers, stream=True, timeout=10)
        return Response(resp.content, content_type=resp.headers.get('content-type', 'image/jpeg'))
    except Exception as e:
        return str(e), 500

@app.route('/download', methods=['POST'])
def download():
    try:
        data = request.json
        video_url = data.get('url')
        if not video_url:
            return jsonify({"success": False, "error": "URL missing"}), 400
        
        result = get_reel_link(video_url)
        
        # If extraction is successful, wrap the thumbnail in our proxy
        if result.get('success') and result.get('thumbnail'):
            original_thumb = result['thumbnail']
            result['thumbnail'] = f"/proxy_image?url={original_thumb}"
            
        return jsonify(result)
    except Exception as e:
        # Catching errors here prevents the whole serverless function from crashing
        return jsonify({"success": False, "error": f"Server Error: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True)