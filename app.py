from flask import Flask, render_template, request, jsonify
from downloader import get_reel_link

app = Flask(__name__)

# This route serves your homepage
@app.route('/')
def index():
    return render_template('index.html')

# This route handles the actual download request
@app.route('/download', methods=['POST'])
def download():
    data = request.json
    video_url = data.get('url')
    
    if not video_url:
        return jsonify({"success": False, "error": "Please provide a valid URL"}), 400

    # This calls the new function in downloader.py
    result = get_reel_link(video_url)
    return jsonify(result)