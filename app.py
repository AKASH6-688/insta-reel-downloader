from flask import Flask, render_template, request, jsonify
from downloader import get_reel_link

app = Flask(__name__, static_folder='static')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download():
    data = request.json
    video_url = data.get('url')
    if not video_url:
        return jsonify({"success": False, "error": "URL missing"}), 400
    return jsonify(get_reel_link(video_url))

if __name__ == '__main__':
    app.run(debug=True)