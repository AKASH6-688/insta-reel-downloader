from flask import Flask, render_template, request, jsonify
from downloader import get_reel_link  # Important: This connects your two files!

app = Flask(__name__, static_folder='static')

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

    # This calls the improved function in downloader.py
    # It now returns Video, Audio, and Cover data
    result = get_reel_link(video_url)
    return jsonify(result)

# For local testing
if __name__ == '__main__':
    app.run(debug=True)